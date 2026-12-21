# The repositories

All are in the munch-group GitHub organization
(`https://github.com/munch-group/<name>`) and checked out side by side in
one folder on the cluster. Student and postdoc projects also go under
munch-group.

## Templates (Copier)

Each template's project files are in `project/`; its own `README.md`,
`CLAUDE.md` and `tools/` are about the template. Template variables use
square brackets (`[[ name ]]`, `[% if %]`) because project files use
`{{ }}`. Releases are tags vX.Y.Z made by CI from the version committed in
`VERSION` (see procedures.md, "Releasing").

- **munch-group-tool**: gwf analysis modules. A module runs on its own
  (`gwf run` in its folder, configured by `analyses.yml`) and as a git
  submodule of an analysis project. Gives every module: `SCHEMA` and
  `build()` in `<package>_workflow.py`, `_gwfmodule.py` (the Module API:
  `m.run`, `m.stamp`, `m.path`, `m.script`, `m.target_name`, `m.workdir`),
  pixi environments `default` (gwf, pyyaml, pytest) and `tool` (the
  analysis software), unit tests, a smoke run of an example dataset, docs,
  CI, releases and weekly template-update pull requests. Question
  `smoke_in_ci`: false when the example needs software or data CI cannot
  fetch (then the smoke run happens in `pixi run release-check`).
- **munch-group-library**: Python libraries (setuptools, `src/` layout),
  tests on Python 3.11–3.14, releases to PyPI (Trusted Publishing) and the
  munch-group conda channel, quartodoc API docs, a review kit, a
  devcontainer. `tools/adopt.py` moves an old repository onto the template.
- **munch-group-project**: analysis projects (a student's or postdoc's
  repository), a Copier template in the parent-project shape: analyses.yml
  of modules as submodules, notebooks, a Quarto book, optional slides and
  thesis. Shares workflow.py, _gwfmodule.py, the release scripts and
  template-update.yml with munch-group-tool (its CI checks they match).

## Modules (from munch-group-tool)

See modules.md for what each does. rfmix, itrails and relate are at
v1.0.0, recalling at v0.1.0.

## Analysis projects (parents)

A parent project lists modules in its `analyses.yml` (each with `path:`,
`output_dir:` and the module's own keys), has them as git submodules in
`modules/<name>` pinned to release tags, and may hold its own steps in a
`<name>_workflow.py` at its root listed with `path: .` (with a `tool`
environment in its pixi.toml). Its `workflow.py` and `_gwfmodule.py` are
copies of the template's.

- **relate1Kgenomes** (public): Relate on 1000 Genomes; own module `onekg`
  (downloads, poplabels, deCODE map) feeding the relate module by file
  paths. Keeps notebooks and earlier results. Moved onto
  munch-group-project v1.0.0 on branch `project-template` (2026-12-21;
  its old notebooks fail lint, Kasper to decide).
- **baboon-itrails** (private): iTRAILS on phased baboon genomes; open
  issues before a real run are listed in its README. Moved onto
  munch-group-project v1.0.0 on branch `project-template` (2026-12-21);
  not yet on GitHub. Pages stays off (private).

## Other

- **project-guide**: Quarto book for newcomers: getting started (laptop,
  cluster, GenomeDK facts, starting a project from munch-group-project),
  daily work (shared tasks, workflows of modules, notebooks in VS Code,
  Quarto, git, Claude Code), background. When to update it: procedures.md,
  "project-guide".
- **claude-skills**: Claude skills, including this one; worked on in its
  own session (see its CLAUDE.md).
