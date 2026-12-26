---
name: munch-group-setup
description: |-
  How Kasper Munch's research setup fits together: the munch-group Copier templates (munch-group-tool for gwf analysis modules, munch-group-library for Python libraries, munch-group-project for analysis projects), their gwf modules (rfmix, itrails, relate, recalling, tsinfer, ghostcatcher) and the projects that use them as git submodules, shared pixi tasks, releases (pixi run release, walls push main, CI tags), copier template updates, GitHub Pages, project-guide, and working in a walls box (walls push, walls fetch, no GitHub). Use when the user asks to create an analysis project, tool module or library, add or update a module in a project, find which module does a task (local ancestry, ghost admixture, variant calling, ARG inference with Relate or tsinfer and tsdate, TRAILS), release a version, update from a template, or whether project-guide needs updating.
  Not for how a population-genetics method works or how to interpret it (use demographic-inference, arg-inference, admixture-introgression or simulation).
---

# The munch-group setup

Kasper's repositories form one system: three Copier templates, the
repositories made from them, and a guide for newcomers. This skill holds
what connects them. How to work *inside* one repository is in that
repository's own `CLAUDE.md` (the templates put one in every repository
they make): read it before changing anything there.

## Ground rules

- **Never push, tag or create releases.** Kasper does that. Commit, then
  give him the commands (normally `walls push main` in the folder).
- **Claude runs in a walls box.** GitHub cannot be reached from inside it:
  no `git fetch`/`clone`/`push` to GitHub, no `gh`. The procedures for
  pushing, fetching and copier updates are in
  [references/procedures.md](references/procedures.md) ("Walls"). Commands
  starting with `walls` and all `gh` commands are Kasper's, run on the host.
- **Template-owned files are not edited in derived repositories**
  (`workflow.py`, `_gwfmodule.py`, `tools/`, `.github/workflows/` in a
  module). Change the template, release it, and update the repositories.
- **Prefer an existing module** over writing a new pipeline step: check the
  catalogue first. A step that only one project needs goes in that project's
  own `<name>_workflow.py`; a reusable one becomes a module; reusable Python
  code without a workflow becomes a library.
- Repositories are checked out side by side in one folder, so a sibling
  checkout (`../relate`) can stand in for GitHub when fetching.

## Where to look

| Question | Read |
|---|---|
| Which repositories exist, what each is for, what is released | [references/repos.md](references/repos.md) |
| Which module does a task; inputs, outputs, version to pin | [references/modules.md](references/modules.md) |
| Create a module, project or library; add or update a module in a project; release; template updates; docs; walls | [references/procedures.md](references/procedures.md) |
| How to build or change a module (rules, gwf facts, pitfalls) | the module's `CLAUDE.md`, and `CLAUDE.md` and `README.md` in munch-group-tool |
| A module's settings and outputs | `docs/configuration.qmd` and `docs/outputs.qmd` in the module, and `SCHEMA` in its `<package>_workflow.py` |
| Whether project-guide needs an update | [references/procedures.md](references/procedures.md) ("project-guide") |
