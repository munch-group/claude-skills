"""Keep eval sessions to this repo's skills.

A `claude -p` session also sees skills that come from outside the repo:
plugins synced from claude.ai (an uploaded copy of a repo skill shows up as
e.g. `baboon-expert:baboon-expert`), account-synced skills
(`anthropic-skills:*`) and skills bundled with Claude Code. Any of these
could stand in for the skill under test, or give a "without" baseline a
copy of it.

isolation_args() starts one session in the workspace, reads the skill and
plugin lists from its init event and stops it before any model call. It
returns claude arguments that:
  - disable every non-builtin plugin (hidden from the session), and
  - deny every remaining skill not in `allowed` with Skill(<name>) rules
    (still listed, but a call is refused).
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path


def session_inventory(ws: Path, timeout: int = 60) -> tuple[list[str], list[dict]]:
    """Skills and plugins a session started in `ws` would see."""
    proc = subprocess.Popen(
        ["claude", "-p", "x", "--output-format", "stream-json", "--verbose",
         "--tools", "Skill", "--no-session-persistence"],
        cwd=ws, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL, text=True)
    try:
        for line in proc.stdout:
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("type") == "system" and ev.get("subtype") == "init":
                return list(ev.get("skills") or []), list(ev.get("plugins") or [])
    finally:
        proc.kill()
        proc.wait(timeout=timeout)
    raise RuntimeError("no init event from claude; cannot list skills")


def isolation_args(ws: Path, allowed: set[str]) -> tuple[list[str], list[str]]:
    """Return (extra claude arguments, names of the outside skills blocked)."""
    skills, plugins = session_inventory(ws)
    disabled = [p["source"] for p in plugins
                if p.get("path") != "builtin" and p.get("source")]
    args: list[str] = []
    blocked = sorted({s for s in skills if s not in allowed})
    if disabled:
        args += ["--settings",
                 json.dumps({"enabledPlugins": {src: False for src in disabled}})]
        # Skills of disabled plugins are hidden; no deny rule needed for them.
        names = {src.split("@", 1)[0] for src in disabled}
        blocked = [s for s in blocked if s.split(":", 1)[0] not in names]
    if blocked:
        args += ["--disallowedTools", ",".join(f"Skill({s})" for s in blocked)]
    return args, sorted(set(blocked) | {f"plugin {d}" for d in disabled})
