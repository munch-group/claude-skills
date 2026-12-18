#!/usr/bin/env python3
"""Run the routing tests in evals/*/questions.md through Claude Code.

Each boundary question (## Bnn blocks) and trigger question (## Tnn blocks,
same format) is sent as a fresh, non-interactive
`claude -p` session. The runner records which skills Claude loaded through
the Skill tool and checks them against the question's lists:

  pass = the Should load skills loaded (all of them, or at least one when
         Match: any), none of the Should not load skills loaded, and no other
         skill from this repo loaded unless it is listed under May also load.

Skills from outside this repo are kept out of the sessions (see
eval_isolation.py): synced plugins, such as an uploaded copy of a repo skill,
are disabled, and other outside skills (account-synced, bundled with Claude
Code) are denied by name. Attempts to call a denied skill are reported but
never fail a test. --allow-outside-skills turns the blocking off.

The sessions run in a temporary folder whose .claude/skills/ holds symlinks
to every skill in skills/, so nothing needs to be installed and the repo's
own files are not in view. Each session may use only the Skill tool, and is
asked to answer in at most two sentences to keep runs cheap.

Usage:
  scripts/run-boundary-evals.py                  # all boundary questions
  scripts/run-boundary-evals.py B03 B24          # selected questions
  scripts/run-boundary-evals.py --pair trigger   # the trigger questions
  scripts/run-boundary-evals.py --pair sperm-chromatin
  scripts/run-boundary-evals.py --repeat 3       # routing is stochastic
  scripts/run-boundary-evals.py --model sonnet   # default: your default model
  scripts/run-boundary-evals.py --list           # show parsed tests, no calls

Results go to evals/results/boundaries-<time>.json (git-ignored) and a
summary is printed. Exit status is 1 if any test failed or errored.
Usage: sessions run on whatever Claude Code is signed in with; on a
subscription they count toward usage limits. The printed dollar figure is
Claude Code's API-equivalent estimate (about $0.35 per prompt on Opus,
measured December 2026), not a charge.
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
ANSWER_HINT = "Answer in at most two sentences."


@dataclass
class Test:
    qid: str
    file: str
    pair: str
    prompt: str
    should: list[str]
    match: str  # "all" | "any"
    may: list[str]
    should_not: list[str]


@dataclass
class Run:
    loaded: list[str] = field(default_factory=list)
    cost: float = 0.0
    answer: str = ""
    error: str = ""


# --------------------------------------------------------------------------
# Parsing
# --------------------------------------------------------------------------
def _skills(value: str) -> list[str]:
    value = re.sub(r"\(Match:.*?\)", "", value).strip()
    if value.lower() in ("", "none"):
        return []
    return [s.strip() for s in value.split(",") if s.strip()]


def parse_tests() -> list[Test]:
    tests = []
    for qfile in sorted(EVALS_DIR.glob("*/questions.md")):
        text = qfile.read_text(encoding="utf-8")
        # Skip the format example inside the ``` fence.
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        for block in re.split(r"(?m)^(?=## [BT]\d+:)", text):
            m = re.match(r"## ([BT]\d+):", block)
            if not m:
                continue
            fields = dict(re.findall(r"(?m)^- ([A-Za-z ]+): (.*)$", block))
            try:
                should_raw = fields["Should load"]
                mm = re.search(r"Match:\s*(all|any)", should_raw)
                tests.append(Test(
                    qid=m.group(1),
                    file=str(qfile.relative_to(REPO)),
                    pair=fields.get("Pair", ""),
                    prompt=fields["Prompt"].strip(),
                    should=_skills(should_raw),
                    match=mm.group(1) if mm else "all",
                    may=_skills(fields.get("May also load", "none")),
                    should_not=_skills(fields.get("Should not load", "none")),
                ))
            except KeyError as e:
                sys.exit(f"{qfile.relative_to(REPO)} {m.group(1)}: missing field {e}")
    ids = [t.qid for t in tests]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        sys.exit(f"duplicate question ids: {sorted(dupes)}")
    return sorted(tests, key=lambda t: (t.qid[0], int(t.qid[1:])))


# --------------------------------------------------------------------------
# Running
# --------------------------------------------------------------------------
def make_workspace() -> Path:
    ws = Path(tempfile.mkdtemp(prefix="skill-routing-"))
    (ws / ".claude" / "skills").mkdir(parents=True)
    for d in sorted(SKILLS_DIR.iterdir()):
        if (d / "SKILL.md").is_file():
            (ws / ".claude" / "skills" / d.name).symlink_to(d.resolve())
    return ws


def run_prompt(prompt: str, ws: Path, model: str | None, timeout: int,
               extra: list[str]) -> Run:
    cmd = ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose",
           "--tools", "Skill", "--append-system-prompt", ANSWER_HINT,
           "--no-session-persistence"]
    if model:
        cmd += ["--model", model]
    cmd += extra
    run = Run()
    try:
        proc = subprocess.run(cmd, cwd=ws, stdin=subprocess.DEVNULL,
                              capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        run.error = f"timeout after {timeout}s"
        return run
    saw_result = False
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "assistant":
            for c in ev.get("message", {}).get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    name = (c.get("input") or {}).get("skill", "")
                    if name and name not in run.loaded:
                        run.loaded.append(name)
                elif c.get("type") == "text" and c.get("text"):
                    run.answer += c["text"]
        elif ev.get("type") == "result":
            saw_result = True
            run.cost = float(ev.get("total_cost_usd") or 0.0)
            if ev.get("is_error"):
                run.error = f"result error: {ev.get('subtype')}"
    if not saw_result and not run.error:
        run.error = (f"exit {proc.returncode}, no result event: "
                     + proc.stderr.strip()[-300:])
    return run


def judge(t: Test, loaded: list[str], repo_skills: set[str]) -> tuple[bool, str]:
    ours = [s for s in loaded if s in repo_skills]
    problems = []
    got = [s for s in t.should if s in ours]
    if t.match == "any" and t.should and not got:
        problems.append(f"none of {', '.join(t.should)} loaded")
    if t.match == "all":
        missing = [s for s in t.should if s not in ours]
        if missing:
            problems.append(f"missing {', '.join(missing)}")
    bad = [s for s in ours if s in t.should_not]
    if bad:
        problems.append(f"wrongly loaded {', '.join(bad)}")
    allowed = set(t.should) | set(t.may) | set(t.should_not)
    unexpected = [s for s in ours if s not in allowed]
    if unexpected:
        problems.append(f"unexpected {', '.join(unexpected)}")
    return (not problems), "; ".join(problems)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def main() -> int:
    ap = argparse.ArgumentParser(
        description="Run boundary routing tests through claude -p.",
        epilog="See the module docstring (head of this file) for details.")
    ap.add_argument("ids", nargs="*", help="question ids such as B03 or T01 (default: all)")
    ap.add_argument("--pair", help="only questions whose pair names this skill")
    ap.add_argument("--repeat", type=int, default=1, help="runs per question (default 1)")
    ap.add_argument("--jobs", type=int, default=4, help="parallel sessions (default 4)")
    ap.add_argument("--model", help="model alias or id (default: your default model)")
    ap.add_argument("--timeout", type=int, default=300, help="seconds per session")
    ap.add_argument("--list", action="store_true", help="list parsed tests and exit")
    ap.add_argument("--allow-outside-skills", action="store_true",
                    help="do not block skills from outside this repo")
    ap.add_argument("--claude-arg", action="append", default=[],
                    help="extra argument passed to claude (repeatable)")
    args = ap.parse_args()

    tests = parse_tests()
    if args.ids:
        want = {i.upper() for i in args.ids}
        unknown = want - {t.qid for t in tests}
        if unknown:
            sys.exit(f"unknown question ids: {sorted(unknown)}")
        tests = [t for t in tests if t.qid in want]
    if args.pair:
        tests = [t for t in tests if args.pair in t.pair]
    if not tests:
        sys.exit("no questions selected")

    if args.list:
        for t in tests:
            print(f"{t.qid}  should[{t.match}]={t.should or '-'}  may={t.may or '-'}  "
                  f"not={t.should_not or '-'}\n      {t.prompt}")
        print(f"{len(tests)} questions")
        return 0

    if not shutil.which("claude"):
        sys.exit("claude (Claude Code CLI) is not on PATH")

    repo_skills = {d.name for d in SKILLS_DIR.iterdir() if (d / "SKILL.md").is_file()}
    ws = make_workspace()
    extra = list(args.claude_arg)
    if not args.allow_outside_skills:
        iso, blocked = isolation_args(ws, repo_skills)
        extra = iso + extra
        print(f"blocking {len(blocked)} outside skills/plugins", flush=True)
    jobs = [(t, r) for t in tests for r in range(args.repeat)]
    print(f"{len(jobs)} sessions ({len(tests)} questions × {args.repeat}), "
          f"{args.jobs} in parallel, model: {args.model or 'default'}", flush=True)

    runs: dict[str, list[Run]] = {t.qid: [] for t in tests}
    started = time.time()
    try:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futs = {pool.submit(run_prompt, t.prompt, ws, args.model, args.timeout,
                                extra): t for t, _ in jobs}
            for n, fut in enumerate(as_completed(futs), 1):
                t = futs[fut]
                run = fut.result()
                runs[t.qid].append(run)
                if run.error:
                    status = "ERROR " + run.error
                else:
                    ok, why = judge(t, run.loaded, repo_skills)
                    status = "pass" if ok else "FAIL " + why
                print(f"[{n}/{len(jobs)}] {t.qid} loaded={run.loaded or '-'} {status}",
                      flush=True)
    finally:
        shutil.rmtree(ws, ignore_errors=True)

    # Summary
    rows, records = [], []
    n_fail = n_err = 0
    total_cost = 0.0
    for t in tests:
        rs = runs[t.qid]
        verdicts = []
        for r in rs:
            total_cost += r.cost
            if r.error:
                verdicts.append((None, r.error))
            else:
                verdicts.append(judge(t, r.loaded, repo_skills))
        passed = sum(1 for ok, _ in verdicts if ok)
        errors = sum(1 for ok, _ in verdicts if ok is None)
        n_err += errors
        n_fail += sum(1 for ok, _ in verdicts if ok is False)
        loaded_sets = sorted({", ".join(r.loaded) or "-" for r in rs if not r.error})
        reasons = sorted({w for ok, w in verdicts if not ok and w})
        rows.append((t.qid, f"{passed}/{len(rs)}", " | ".join(loaded_sets), "; ".join(reasons)))
        records.append({
            "id": t.qid, "file": t.file, "pair": t.pair, "prompt": t.prompt,
            "should_load": t.should, "match": t.match, "may_also_load": t.may,
            "should_not_load": t.should_not,
            "runs": [{"loaded": r.loaded, "pass": v[0], "reason": v[1],
                      "cost_usd": r.cost, "answer": r.answer, "error": r.error}
                     for r, v in zip(rs, verdicts)],
        })

    print("\n| ID | Passed | Skills loaded | Problem |\n|---|---|---|---|")
    for r in rows:
        print("| " + " | ".join(r) + " |")
    n_runs = sum(len(v) for v in runs.values())
    print(f"\n{n_runs - n_fail - n_err}/{n_runs} runs passed, {n_fail} failed, "
          f"{n_err} errors; API-equivalent ${total_cost:.2f}; {time.time() - started:.0f}s")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out = RESULTS_DIR / f"boundaries-{datetime.now():%Y%m%d-%H%M%S}.json"
    out.write_text(json.dumps({
        "run_at": datetime.now().isoformat(timespec="seconds"),
        "model": args.model or "default", "repeat": args.repeat,
        "answer_hint": ANSWER_HINT,
        "outside_skills_blocked": not args.allow_outside_skills,
        "api_equivalent_usd": round(total_cost, 4),
        "results": records}, indent=2, ensure_ascii=False))
    print(f"results: {out.relative_to(REPO)}")
    return 1 if (n_fail or n_err) else 0


if __name__ == "__main__":
    sys.exit(main())
