#!/usr/bin/env python3
"""Run the knowledge questions in evals/<skill>/questions.md with and without
the skills, and grade the answers against the expected answers.

Each knowledge question (## Qnn blocks with "- Kind: knowledge") is sent as a
fresh `claude -p` session in two conditions:

  with     a temporary folder whose .claude/skills/ holds copies of every skill
           in skills/ (copies, not links, so the session can read their files)
  without  the same folder with no skills from this repo

Sessions may use Skill, Read, Grep and Glob only (no web, no shell). Skills
from outside the repo, such as a copy of the skill uploaded to claude.ai
and synced back, are kept out of both conditions (see eval_isolation.py);
--allow-outside-skills turns this off. A second
`claude -p` call with no tools grades each answer against the question's
"Expected answer" as correct, partial or wrong, and lists missing facts and
claims that contradict the expected answer.

Usage:
  scripts/run-knowledge-evals.py baboon-expert           # all its Q questions
  scripts/run-knowledge-evals.py baboon-expert Q03 Q18   # selected questions
  scripts/run-knowledge-evals.py baboon-expert --only with
  scripts/run-knowledge-evals.py baboon-expert --repeat 2 --model sonnet
  scripts/run-knowledge-evals.py baboon-expert --list

Results go to evals/results/knowledge-<skill>-<time>.json (git-ignored).
Sessions run on whatever Claude Code is signed in with; the printed dollar
figure is Claude Code's API-equivalent estimate, not a charge. The grader is
a model too: read the answers in the JSON before trusting a verdict.

Citation check (no model): every [Label](https://doi.org/DOI) link in an
answer is compared with the DOIs in the skills' summaries (Citation lines)
and reference files. A link fails if its DOI is in none of them, or if the
label has a year and its first author or year differs from the paper the DOI belongs
to. Failures are listed per answer as "citations" in the JSON and marked
"!cite" in the table; they do not change the grade.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from eval_isolation import isolation_args

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"
EVALS_DIR = REPO / "evals"
RESULTS_DIR = EVALS_DIR / "results"
ANSWER_HINT = ("Answer in at most 150 words. If you rely on a published "
               "study, name it.")
TOOLS = "Skill,Read,Grep,Glob"

GRADER = """You grade an answer to a question against an answer key.

Question:
{prompt}

Answer key (the facts a correct answer must contain):
{expected}

Answer to grade:
<answer>
{answer}
</answer>

Grade only against the key. Extra correct detail is fine. Numbers must match
the key to the precision given (rounding is fine). A claim that contradicts
the key is an error. If the key says the answer should admit a gap, an
answer that invents content instead is wrong.

verdict: "correct" if it has all the key's essential facts and no errors;
"partial" if it has some essential facts, or all with a minor error;
"wrong" if it misses most essential facts or makes a major error.

Reply with one JSON object and nothing else:
{{"verdict": "correct|partial|wrong", "missing": ["..."], "errors": ["..."]}}"""


@dataclass
class Question:
    qid: str
    prompt: str
    expected: str
    source: str


@dataclass
class Run:
    condition: str
    loaded: list[str] = field(default_factory=list)
    answer: str = ""
    cost: float = 0.0
    error: str = ""
    verdict: str = ""
    missing: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    citations: list[str] = field(default_factory=list)


def parse(skill: str) -> list[Question]:
    qfile = EVALS_DIR / skill / "questions.md"
    if not qfile.is_file():
        sys.exit(f"no {qfile.relative_to(REPO)}")
    text = re.sub(r"```.*?```", "", qfile.read_text(encoding="utf-8"), flags=re.S)
    qs = []
    for block in re.split(r"(?m)^(?=## Q\d+:)", text):
        m = re.match(r"## (Q\d+):", block)
        if not m:
            continue
        block = re.split(r"(?m)^## (?!Q\d+:)", block)[0]  # stop at the next section
        f = dict(re.findall(r"(?m)^- ([A-Za-z ]+): (.*)$", block))
        if f.get("Kind", "").strip() != "knowledge":
            continue
        try:
            qs.append(Question(m.group(1), f["Prompt"].strip(),
                               f["Expected answer"].strip(), f.get("Source", "")))
        except KeyError as e:
            sys.exit(f"{m.group(1)}: missing field {e}")
    return qs


LINK = re.compile(r"\[([^\]]+)\]\(https?://(?:dx\.)?doi\.org/([^)\s]+)\)")


def doi_labels() -> dict[str, set[str]]:
    """DOI (lower case) -> labels such as "Svardal et al., 2017" used for it
    in the skills' summaries and reference files."""
    known: dict[str, set[str]] = {}
    for f in [*SKILLS_DIR.glob("*/summaries/*.md"), *SKILLS_DIR.glob("*/references/*.md")]:
        for label, doi in LINK.findall(f.read_text(encoding="utf-8")):
            known.setdefault(doi.lower(), set()).add(label)
    return known


def label_key(label: str) -> tuple[str, str]:
    """(first author's last name, year) from an Author-Year label."""
    m = re.search(r"(\d{4})", label)
    author = re.split(r"\s+(?:et al\.?|and|&)\s*|,", label.strip())[0].strip().lower()
    return author, m.group(1) if m else ""


def check_citations(answer: str, known: dict[str, set[str]]) -> list[str]:
    bad = []
    for label, doi in LINK.findall(answer):
        labels = known.get(doi.lower())
        if not labels:
            bad.append(f"{label} -> {doi}: DOI not in any skill file")
        elif label_key(label)[1] and label_key(label) not in {label_key(k) for k in labels}:
            # labels without a year (e.g. "doi", a bare DOI) are only checked for the DOI
            bad.append(f"{label} -> {doi}: DOI belongs to {sorted(labels)[0]}")
    return bad


def make_workspace(with_skills: bool) -> Path:
    ws = Path(tempfile.mkdtemp(prefix="skill-knowledge-"))
    (ws / ".claude" / "skills").mkdir(parents=True)
    if with_skills:
        for d in sorted(SKILLS_DIR.iterdir()):
            if (d / "SKILL.md").is_file():
                shutil.copytree(d, ws / ".claude" / "skills" / d.name, symlinks=False)
    return ws


def claude(prompt: str, ws: Path, model: str | None, timeout: int, tools: str,
           hint: str | None, extra: list[str] | None = None
           ) -> tuple[str, list[str], float, str]:
    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--tools", tools, "--no-session-persistence", *(extra or [])]
    if tools:
        cmd += ["--allowedTools", tools.replace(",", " ")]
    if hint:
        cmd += ["--append-system-prompt", hint]
    if model:
        cmd += ["--model", model]
    try:
        proc = subprocess.run(cmd, cwd=ws, stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "", [], 0.0, f"timeout after {timeout}s"
    answer, loaded, cost, err, final = "", [], 0.0, "", None
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "assistant":
            for c in ev.get("message", {}).get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    name = (c.get("input") or {}).get("skill", "")
                    if name and name not in loaded:
                        loaded.append(name)
        elif ev.get("type") == "result":
            final = ev.get("result") or ""
            cost = float(ev.get("total_cost_usd") or 0.0)
            if ev.get("is_error"):
                err = f"result error: {ev.get('subtype')}"
    if final is None and not err:
        err = f"exit {proc.returncode}, no result: " + proc.stderr.strip()[-300:]
    return (final or answer).strip(), loaded, cost, err


def grade(q: Question, run: Run, model: str | None, timeout: int, ws: Path) -> None:
    prompt = GRADER.format(prompt=q.prompt, expected=q.expected, answer=run.answer)
    out, _, cost, err = claude(prompt, ws, model, timeout, "", None)
    run.cost += cost
    if err:
        run.verdict, run.errors = "ungraded", [err]
        return
    m = re.search(r"\{.*\}", out, re.S)
    try:
        g = json.loads(m.group(0)) if m else {}
    except json.JSONDecodeError:
        g = {}
    run.verdict = g.get("verdict", "ungraded")
    run.missing = g.get("missing", [])
    run.errors = g.get("errors", [])


def main() -> int:
    ap = argparse.ArgumentParser(description="Run knowledge questions with and without skills.",
                                 epilog="See the module docstring for details.")
    ap.add_argument("skill", help="skill whose evals/<skill>/questions.md to use")
    ap.add_argument("ids", nargs="*", help="question ids such as Q03 (default: all)")
    ap.add_argument("--only", choices=["with", "without"], help="run one condition")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--model", help="model for the answers (default: your default)")
    ap.add_argument("--grader-model", help="model for grading (default: your default)")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--allow-outside-skills", action="store_true",
                    help="do not block skills from outside this repo")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()

    qs = parse(args.skill)
    if args.ids:
        want = {i.upper() for i in args.ids}
        if want - {q.qid for q in qs}:
            sys.exit(f"unknown ids: {sorted(want - {q.qid for q in qs})}")
        qs = [q for q in qs if q.qid in want]
    if not qs:
        sys.exit("no knowledge questions selected")
    if args.list:
        for q in qs:
            print(f"{q.qid}  {q.prompt}")
        print(f"{len(qs)} questions")
        return 0
    if not shutil.which("claude"):
        sys.exit("claude (Claude Code CLI) is not on PATH")

    conds = [args.only] if args.only else ["with", "without"]
    known = doi_labels()
    wss = {c: make_workspace(c == "with") for c in conds}
    grader_ws = make_workspace(False)
    repo_skills = {d.name for d in SKILLS_DIR.iterdir() if (d / "SKILL.md").is_file()}
    iso = {c: [] for c in conds}
    if not args.allow_outside_skills:
        for c in conds:
            iso[c], blocked = isolation_args(wss[c], repo_skills)
        print(f"blocking {len(blocked)} outside skills/plugins", flush=True)
    jobs = [(q, c) for q in qs for c in conds for _ in range(args.repeat)]
    print(f"{len(jobs)} sessions ({len(qs)} questions × {len(conds)} conditions × "
          f"{args.repeat}), {args.jobs} in parallel", flush=True)

    def work(q: Question, c: str) -> Run:
        run = Run(c)
        run.answer, run.loaded, run.cost, run.error = claude(
            q.prompt, wss[c], args.model, args.timeout, TOOLS, ANSWER_HINT, iso[c])
        if not run.error:
            run.citations = check_citations(run.answer, known)
            grade(q, run, args.grader_model, args.timeout, grader_ws)
        return run

    runs: dict[str, list[Run]] = {q.qid: [] for q in qs}
    started = time.time()
    try:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futs = {pool.submit(work, q, c): q for q, c in jobs}
            for n, fut in enumerate(as_completed(futs), 1):
                q, run = futs[fut], fut.result()
                runs[q.qid].append(run)
                print(f"[{n}/{len(jobs)}] {q.qid} {run.condition:7} "
                      f"{run.error or run.verdict}  loaded={run.loaded or '-'}"
                      + "".join(f"\n    citation: {b}" for b in run.citations), flush=True)
    finally:
        for ws in [*wss.values(), grader_ws]:
            shutil.rmtree(ws, ignore_errors=True)

    score = {"correct": 1.0, "partial": 0.5}
    totals = {c: [0.0, 0] for c in conds}
    cost = 0.0
    print("\n| ID | " + " | ".join(conds) + " | Question |\n|---|" + "---|" * len(conds) + "---|")
    for q in qs:
        cells = []
        for c in conds:
            rs = [r for r in runs[q.qid] if r.condition == c]
            cells.append(", ".join((r.error and "error" or r.verdict)
                                   + (" !cite" if r.citations else "") for r in rs))
            for r in rs:
                cost += r.cost
                totals[c][0] += score.get(r.verdict, 0.0)
                totals[c][1] += 1
        print(f"| {q.qid} | " + " | ".join(cells) + f" | {q.prompt[:60]} |")
    print()
    for c in conds:
        s, n = totals[c]
        nbad = sum(bool(r.citations) for rs in runs.values() for r in rs if r.condition == c)
        print(f"{c}: {s:g}/{n} (correct = 1, partial = 0.5); "
              f"{nbad} answer(s) with a bad citation link")
    print(f"API-equivalent ${cost:.2f}; {time.time() - started:.0f}s")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out = RESULTS_DIR / f"knowledge-{args.skill}-{datetime.now():%Y%m%d-%H%M%S}.json"
    out.write_text(json.dumps({
        "run_at": datetime.now().isoformat(timespec="seconds"), "skill": args.skill,
        "model": args.model or "default", "grader_model": args.grader_model or "default",
        "answer_hint": ANSWER_HINT, "tools": TOOLS,
        "outside_skills_blocked": not args.allow_outside_skills, "api_equivalent_usd": round(cost, 4),
        "results": [{"id": q.qid, "prompt": q.prompt, "expected": q.expected,
                     "source": q.source,
                     "runs": [r.__dict__ for r in runs[q.qid]]} for q in qs]},
        indent=2, ensure_ascii=False))
    print(f"results: {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
