"""Build references/modules.md from the modules' own metadata.

Each module made from munch-group-tool has a module.yml (summary, tasks,
status, inputs, outputs, settings, notes) and its released version in
pixi.toml. Give the module checkouts as arguments:

    pixi exec --spec pyyaml --spec python python scripts/build_catalogue.py ../rfmix ../itrails ...

and commit the regenerated references/modules.md. Run it after a module is
added or released.
"""

import re
import sys
from pathlib import Path

import yaml

HEADER = """\
# Module catalogue

gwf analysis modules made from munch-group-tool, generated from each
module's `module.yml` by `scripts/build_catalogue.py` (do not edit by hand).
Add a module to a project with `pixi run add-module <name>` (the newest
release; `--from ../<name>` in a walls box) and use released versions. Each
module's full settings are in its `docs/configuration.qmd` and `SCHEMA`, its
outputs in `docs/outputs.qmd`; docs are published at
`https://munch-group.github.io/<name>/`.
"""


def version(folder):
    text = (folder / "pixi.toml").read_text()
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, re.M)
    return m.group(1) if m else "unknown"


def entry(folder):
    meta = yaml.safe_load((folder / "module.yml").read_text())
    name = folder.resolve().name
    v = version(folder)
    lines = [f"## {name} — {meta['summary']}", ""]
    tasks = ", ".join(meta.get("tasks") or [])
    released = f"v{v}" if v != "0.0.0" else "not released yet"
    lines.append(f"- Repo: https://github.com/munch-group/{name} · {released} · {meta.get('status', '')}")
    if tasks:
        lines.append(f"- Tasks: {tasks}")
    for key, label in [("inputs", "Inputs"), ("outputs", "Outputs")]:
        items = meta.get(key) or []
        if items:
            lines.append(f"- {label}:")
            lines += [f"  - {item}" for item in items]
    if meta.get("settings"):
        lines.append("- Main settings: " + ", ".join(f"`{s}`" for s in meta["settings"]))
    if meta.get("notes"):
        lines.append(f"- Notes: {' '.join(str(meta['notes']).split())}")
    return "\n".join(lines)


def main(folders):
    if not folders:
        sys.exit(__doc__)
    entries = [entry(Path(f)) for f in sorted(folders, key=lambda f: Path(f).resolve().name)]
    out = Path(__file__).resolve().parent.parent / "references" / "modules.md"
    out.write_text(HEADER + "\n" + "\n\n".join(entries) + "\n")
    print(f"wrote {out} ({len(entries)} modules)")


if __name__ == "__main__":
    main(sys.argv[1:])
