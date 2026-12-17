"""Print a paper's trimmed text compactly for summarising: joins wrapped lines,
and shortens the Methods section to its first --methods characters (default 6000).
Usage: python3 show.py SLUG [--methods N]"""
import re, sys
from pathlib import Path

slug = sys.argv[1]
keep = int(sys.argv[sys.argv.index("--methods") + 1]) if "--methods" in sys.argv else 6000
t = (Path(__file__).parent / "private" / f"{slug}.trim.txt").read_text()
t = re.sub(r"-\n(?=[a-z])", "", t)               # de-hyphenate line breaks
t = re.sub(r"(?<![.:?!\n])\n(?!\n)", " ", t)       # join wrapped lines
t = re.sub(r"[ \t]+", " ", t)
HEAD = r"(?:^|\n)\s*(?:#+ )?(?:\d+\.?\s*)?(MATERIALS? AND METHODS|Materials? and [Mm]ethods|METHODS|Methods)\s*(?:\n|$)"
NEXT = r"\n\s*(?:#+ )?(?:\d+\.?\s*)?(RESULTS|Results|DISCUSSION|Discussion|Results and Discussion|SUPPLEMENTARY|Supplementary|Acknowledg|ACKNOWLEDG)"
m = re.search(HEAD, t)
if m:
    n = re.search(NEXT, t[m.end():])
    end = m.end() + n.start() if n else len(t)
    meth = t[m.start():end]
    if len(meth) > keep:
        t = t[:m.start()] + meth[:keep] + f"\n[... methods cut: {len(meth) - keep} chars ...]\n" + t[end:]
print(t)
