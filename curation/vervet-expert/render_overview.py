#!/usr/bin/env python3
"""Render overview.src.md into skills/vervet-expert/references/overview.md.

In the source, {slug} stands for a citation of summaries/<slug>.md. Each is
replaced by an Author-Year link to the paper's DOI, both taken from the
summary's Citation and DOI lines, so links never drift from the summaries.
Papers sharing an Author-Year label get a, b in the alphabetical order of
their slugs (as in references/papers.md). Fails on an unknown slug.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent.parent / "skills" / "vervet-expert"


def citations():
    raw = {}
    for f in sorted((SKILL / "summaries").glob("*.md")):
        if f.name == "TEMPLATE.md":
            continue
        s = f.read_text()
        label = re.search(r"Citation:\*\* \[([^\]]+)\]", s).group(1)
        doi = re.search(r"\*\*DOI:\*\* *(\S+)", s).group(1)
        raw[f.stem] = (label, doi)
    by_label = defaultdict(list)
    for slug, (label, _) in raw.items():
        by_label[label].append(slug)
    out = {}
    for label, slugs in by_label.items():
        for i, slug in enumerate(sorted(slugs)):
            suffix = "abcdefgh"[i] if len(slugs) > 1 else ""
            doi = raw[slug][1].replace("<", "%3C").replace(">", "%3E")
            out[slug] = f"[{label}{suffix}](https://doi.org/{doi})"
    return out


def main():
    cites = citations()
    src = (HERE / "overview.src.md").read_text()
    missing = sorted({m for m in re.findall(r"\{([a-z0-9-]+)\}", src) if m not in cites})
    if missing:
        sys.exit(f"unknown slugs: {missing}")
    # A run of {slug} tokens separated only by whitespace is one citation
    # group: "(A; B)" in prose, "A; B" in table rows (lines starting "|").
    run = re.compile(r"\{[a-z0-9-]+\}(?:\s+\{[a-z0-9-]+\})*")

    def group(line_start, m):
        links = "; ".join(cites[s] for s in re.findall(r"\{([a-z0-9-]+)\}", m.group(0)))
        return links if line_start else f"({links})"

    out = []
    pos = 0
    for m in run.finditer(src):
        line = src[src.rfind("\n", 0, m.start()) + 1:m.start()]
        out.append(src[pos:m.start()])
        out.append(group(line.lstrip().startswith("|"), m))
        pos = m.end()
    out.append(src[pos:])
    text = "".join(out)
    note = ("<!-- Generated from curation/vervet-expert/overview.src.md by "
            "render_overview.py; edit the source, not this file. -->\n")
    (SKILL / "references" / "overview.md").write_text(note + text)
    print(f"wrote overview.md with {len(re.findall(r'https://doi.org/', text))} citation links")


if __name__ == "__main__":
    main()
