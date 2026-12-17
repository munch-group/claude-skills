#!/usr/bin/env python3
"""Validate skill folders under skills/.

Checks, per skill:
  * SKILL.md exists and starts with YAML frontmatter holding only `name` and
    `description`.
  * name: lowercase letters, digits and hyphens, at most 64 characters, does
    not contain "claude" or "anthropic", and equals the folder name.
  * description: 1-1024 characters, no XML tags.
  * Every relative file referenced from SKILL.md (markdown links and
    backtick-quoted paths) exists inside the skill folder. A missing file on
    a line that contains "TODO" is a warning (planned, not yet written).
  * The folder is under 30 MB uncompressed (symlinks followed, as in the ZIP).
  * No PDFs, e-books or full-text folders inside the skill (they would end up
    in the ZIP even though .gitignore keeps them out of git).

Usage:
  scripts/validate.py              # all skills
  scripts/validate.py NAME [...]   # selected skills
  scripts/validate.py --strict     # warnings count as errors

Exit status is 1 if any skill has errors (or warnings with --strict).
Uses PyYAML when installed; otherwise a small built-in parser that handles
plain, quoted and block-scalar (| and >) values.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO / "skills"

MAX_NAME = 64
MAX_DESC = 1024
MAX_BYTES = 30 * 1024 * 1024
ALLOWED_KEYS = {"name", "description"}
NAME_RE = re.compile(r"^[a-z0-9-]+$")
RESERVED = ("claude", "anthropic")
XML_TAG_RE = re.compile(r"<\s*/?\s*[A-Za-z][\w:.-]*(\s[^<>]*)?/?\s*>")
FORBIDDEN_SUFFIXES = {".pdf", ".epub", ".djvu", ".mobi"}
FORBIDDEN_DIRS = {"fulltext", "fulltexts", "full-texts", "full_texts", "private"}

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BACKTICK_RE = re.compile(r"`([^`\s]+)`")
PATH_PREFIXES = ("references/", "scripts/", "assets/", "summaries/", "./")
FILE_EXT_RE = re.compile(r"\.(md|txt|py|r|R|sh|json|ya?ml|csv|tsv|bib|ipynb|slim)$")


# --------------------------------------------------------------------------
# Frontmatter
# --------------------------------------------------------------------------
def split_frontmatter(text: str) -> tuple[str, str]:
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        raise ValueError("SKILL.md must start with '---' (YAML frontmatter)")
    for i in range(1, len(lines)):
        if lines[i].rstrip("\r\n") == "---":
            return "".join(lines[1:i]), "".join(lines[i + 1 :])
    raise ValueError("frontmatter is not closed with '---'")


def _unquote(v: str) -> str:
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] == '"':
        return bytes(v[1:-1], "utf-8").decode("unicode_escape")
    if len(v) >= 2 and v[0] == v[-1] == "'":
        return v[1:-1].replace("''", "'")
    return v


def _parse_simple_yaml(fm: str) -> dict:
    """Minimal parser for flat `key: value` mappings with block scalars."""
    data: dict = {}
    lines = fm.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            raise ValueError(f"cannot parse frontmatter line: {line!r}")
        key, rest = m.group(1), m.group(2).rstrip()
        if key in data:
            raise ValueError(f"duplicate frontmatter key: {key}")
        bm = re.match(r"^([|>])([+-]?)$", rest)
        if bm:
            style, chomp = bm.groups()
            block = []
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith((" ", "\t"))):
                block.append(lines[i])
                i += 1
            nonblank = [b for b in block if b.strip()]
            indent = min((len(b) - len(b.lstrip()) for b in nonblank), default=0)
            block = [b[indent:] if b.strip() else "" for b in block]
            if style == "|":
                value = "\n".join(block)
            else:  # folded: single newlines become spaces, blank lines newlines
                paras, cur = [], []
                for b in block:
                    if b == "":
                        paras.append(" ".join(cur))
                        cur = []
                    else:
                        cur.append(b)
                paras.append(" ".join(cur))
                value = "\n".join(paras)
            stripped = value.rstrip("\n")
            if chomp == "-":
                value = stripped
            elif chomp == "+":
                value = value + "\n"
            else:
                value = stripped + "\n" if stripped else ""
            data[key] = value
            continue
        data[key] = _unquote(rest)
        i += 1
    return data


def parse_frontmatter(fm: str) -> dict:
    try:
        import yaml  # type: ignore
    except ImportError:
        return _parse_simple_yaml(fm)
    data = yaml.safe_load(fm)
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a YAML mapping")
    return data


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------
def folder_size(path: Path) -> int:
    total = 0
    for root, dirs, files in os.walk(path, followlinks=True):
        for f in files:
            try:
                total += (Path(root) / f).stat().st_size
            except FileNotFoundError:
                pass  # dangling symlink; reported elsewhere if referenced
    return total


def referenced_paths(body: str):
    """Yield (line_no, line, target) for each relative reference in the body."""
    in_fence = False
    for n, line in enumerate(body.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for m in MD_LINK_RE.finditer(line):
            target = m.group(1)
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue  # URL, mailto:, in-page anchor
            yield n, line, target.split("#", 1)[0]
        for m in BACKTICK_RE.finditer(line):
            target = m.group(1)
            if target.startswith(("/", "~", "http")):
                continue
            if target.startswith(PATH_PREFIXES) or ("/" in target and FILE_EXT_RE.search(target)):
                yield n, line, target


def validate_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"missing {skill_md.relative_to(REPO)}"], warnings

    text = skill_md.read_text(encoding="utf-8")
    try:
        fm, body = split_frontmatter(text)
        data = parse_frontmatter(fm)
    except Exception as e:  # noqa: BLE001
        return [f"frontmatter: {e}"], warnings

    extra = set(data) - ALLOWED_KEYS
    if extra:
        errors.append(f"frontmatter has keys other than name/description: {sorted(extra)}")

    # name
    name = data.get("name")
    if not isinstance(name, str) or not name:
        errors.append("name is missing or not a string")
    else:
        if len(name) > MAX_NAME:
            errors.append(f"name is {len(name)} characters (max {MAX_NAME})")
        if not NAME_RE.match(name):
            errors.append(f"name {name!r} must contain only lowercase letters, digits and hyphens")
        for word in RESERVED:
            if word in name.lower():
                errors.append(f"name {name!r} must not contain {word!r}")
        if name != skill_dir.name:
            errors.append(f"name {name!r} does not match folder name {skill_dir.name!r}")

    # description
    desc = data.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("description is missing or empty")
    else:
        if len(desc) > MAX_DESC:
            errors.append(f"description is {len(desc)} characters (max {MAX_DESC})")
        tag = XML_TAG_RE.search(desc)
        if tag:
            errors.append(f"description contains an XML tag: {tag.group(0)!r}")

    # referenced files
    root = skill_dir.resolve()
    seen = set()
    for n, line, target in referenced_paths(body):
        if (target, n) in seen or not target:
            continue
        seen.add((target, n))
        where = f"SKILL.md body line {n}: {target}"
        dest = (skill_dir / target)
        # Lexical check: the path must stay inside the skill folder (it is
        # the ZIP root). Symlinks inside the folder may point elsewhere.
        if os.path.normpath(target).startswith(".."):
            errors.append(f"{where} points outside the skill folder (not in the ZIP)")
            continue
        exists = dest.is_dir() if target.endswith("/") else dest.exists()
        if not exists:
            if "TODO" in line:
                warnings.append(f"{where} not written yet (TODO)")
            else:
                errors.append(f"{where} does not exist")

    # forbidden content
    for root_, dirs, files in os.walk(skill_dir, followlinks=True):
        rel_root = Path(root_).relative_to(skill_dir)
        for d in dirs:
            if d.lower() in FORBIDDEN_DIRS:
                errors.append(f"forbidden folder in skill (full texts stay out): {rel_root / d}")
        for f in files:
            if Path(f).suffix.lower() in FORBIDDEN_SUFFIXES:
                errors.append(f"forbidden file in skill (full texts stay out): {rel_root / f}")
            p = Path(root_) / f
            if p.is_symlink() and not p.exists():
                errors.append(f"dangling symlink: {rel_root / f}")

    size = folder_size(skill_dir)
    if size >= MAX_BYTES:
        errors.append(f"folder is {size / 2**20:.1f} MiB uncompressed (limit 30 MiB)")

    if re.search(r"\bTODO\b", body):
        warnings.append("SKILL.md body still contains TODO markers")

    return errors, warnings


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("skills", nargs="*", help="skill names (default: all)")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--quiet", action="store_true", help="print only problems")
    args = ap.parse_args()

    if args.skills:
        dirs = [SKILLS_DIR / s for s in args.skills]
    else:
        dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not dirs:
        print("no skills found", file=sys.stderr)
        return 1

    failed = False
    for d in dirs:
        if not d.is_dir():
            print(f"✗ {d.name}: no such skill folder {d.relative_to(REPO)}")
            failed = True
            continue
        errors, warnings = validate_skill(d)
        bad = bool(errors) or (args.strict and bool(warnings))
        failed |= bad
        if bad or warnings or not args.quiet:
            mark = "✗" if bad else ("!" if warnings else "✓")
            print(f"{mark} {d.name}")
        for e in errors:
            print(f"    error:   {e}")
        for w in warnings:
            print(f"    warning: {w}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
