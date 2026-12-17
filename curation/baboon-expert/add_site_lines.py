#!/usr/bin/env python3
"""Add or refresh the "- **Sites:**" line in every baboon summary.

Usage: python3 -I add_site_lines.py

Reads skills/baboon-expert/references/locality-mentions.tsv and
localities.tsv. For each summary, lists the areas the paper's places
belong to (with the number of its sampling sites in each) and any
sampling sites outside a named area. The line goes right after the
"Population / site" field (and any indented lines under it). Papers
with no locality mentions get "- **Sites:** none (no field locality)".
Idempotent: an existing Sites line is replaced.
"""
import csv, os, re
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SK = os.path.join(HERE, "..", "..", "skills", "baboon-expert")
SUM = os.path.join(SK, "summaries")
REF = os.path.join(SK, "references")

locs = {r["id"]: r for r in csv.DictReader(
    open(os.path.join(REF, "localities.tsv"), encoding="utf-8"), delimiter="\t")}
by_paper = defaultdict(set)
for m in csv.DictReader(open(os.path.join(REF, "locality-mentions.tsv"),
                             encoding="utf-8"), delimiter="\t"):
    if m["locality"]:
        by_paper[m["paper"]].add(m["locality"])


def line_for(slug):
    ids = by_paper.get(slug)
    if not ids:
        return "- **Sites:** none (no field locality)"
    areas, loose = defaultdict(int), []
    for i in ids:
        l = locs[i]
        if l["kind"] == "site" and l["parent"]:
            areas[l["parent"]] += 1
        elif l["kind"] == "site":
            loose.append(i)
        else:
            areas[i] += 0
    parts = [f"`{a}`" + (f" ({n} site{'s' if n > 1 else ''})" if n else "")
             for a, n in sorted(areas.items())]
    total = sum(areas.values()) + len(loose)
    if len(parts) > 12:  # range-wide sampling: summarise by country
        ctry = sorted({locs[i]["country"] for i in ids})
        return (f"- **Sites:** range-wide, {len(ids)} localities in "
                f"{len(ctry)} countries ({', '.join(ctry)}) — "
                f"`scripts/geo.py paper {slug}`")
    if len(parts) + len(loose) <= 12:
        parts += [f"`{s}`" for s in sorted(loose)]
    elif loose:
        parts.append(f"{len(loose)} further sites outside named areas")
    tail = (f" — {total} sampling sites in all: `scripts/geo.py paper {slug}`"
            if total > 3 else "")
    return "- **Sites:** " + ", ".join(parts) + tail


def main():
    n = 0
    for f in sorted(os.listdir(SUM)):
        if not f.endswith(".md") or f == "TEMPLATE.md":
            continue
        path = os.path.join(SUM, f)
        lines = open(path, encoding="utf-8").read().split("\n")
        lines = [l for l in lines if not l.startswith("- **Sites:**")]
        i = next(k for k, l in enumerate(lines) if l.startswith("- **Population / site:**"))
        j = i + 1
        while j < len(lines) and (lines[j].startswith("  ") or lines[j] == "" and
                                  j + 1 < len(lines) and lines[j + 1].startswith("  ")):
            j += 1
        lines.insert(j, line_for(f[:-3]))
        open(path, "w", encoding="utf-8").write("\n".join(lines))
        n += 1
    print(f"updated {n} summaries")


if __name__ == "__main__":
    main()
