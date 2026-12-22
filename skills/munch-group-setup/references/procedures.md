# Procedures

Commands marked **(Kasper)** run on the host, not in the walls box: give
them to Kasper instead of running them. Run every `gh` command outside the
repository folder, with `--repo munch-group/<name>`.

`walls` and `gh` work only in a host shell without a box's proxy settings.
"Failed to connect to proxy-default port 3128" (from `walls push`) or
"proxyconnect tcp ... :3128" (from `gh`) means the shell is in a box or
inherited a box's `HTTPS_PROXY` (e.g. a tmux session started in one): use
a fresh host shell, or `unset HTTPS_PROXY https_proxy HTTP_PROXY
http_proxy`. A `!` command in Claude Code runs in the box, where `gh` has
no login and no GitHub access.

## Walls

- Commit in the box with the repository's own identity
  (`git config user.name` / `user.email`, never `--global`); if it is
  missing, set it in the repository.
- **Push (Kasper):** `walls push main` in the folder. A new repository
  first needs `gh repo create munch-group/<name> --public` (or `--private`)
  and `walls push --setup https://github.com/munch-group/<name>.git`.
  `--setup` does not add an `origin` remote; add it yourself (local config
  only): `git remote add origin https://github.com/munch-group/<name>.git`.
  A submodule needs `walls push --setup URL --submodule PATH` once, run in
  the parent's top folder.
- A worktree or submodule folder cannot be pushed from (its `.git` is a
  file): push the branch from the main checkout of the repository.
- "CONNECT tunnel failed, response 503" from walls push: transient; retry
  before changing anything (unless the repository does not exist yet).
- **Fetch:** plain `git fetch` to GitHub is impossible. Kasper runs
  `walls fetch` (walls ≥ 0.4.22) in the folder, which leaves
  `walls-fetch.bundle`; then, in the box:
  `git fetch walls-fetch.bundle +refs/remotes/origin/main:refs/remotes/origin/main && git merge origin/main && rm walls-fetch.bundle`.
  Or fetch from a sibling checkout: `git fetch ../<repo> main`.
- **copier update** cannot reach GitHub either. Run
  `scripts/copier-update-offline.sh` (this skill's) in the repository's top
  folder, everything committed (`--to vX.Y.Z`, default the newest release;
  `--dry-run`). It reads the template and current version from
  `.copier-answers.yml`, finds a copy of the template (`--template DIR`, or
  `$MUNCH_TEMPLATES/<name>`, `../<name>`, `../../<name>`, `../../../<name>`),
  clones it to a temporary folder, tags its "Release vX.Y.Z" commits (local
  checkouts have no tags: walls fetch brings none), and runs copier update
  against it, so `_commit` comes out as the tag. Without a copy it prints
  commands for Kasper to run on the host (`gh api .../tarball/vX.Y.Z` for
  the current and the target release, committed and tagged in a new folder)
  and exits 2; run it again with `--template` that folder. By hand, the
  core of it is:

  ```bash
  export GIT_CONFIG_COUNT=1 \
    GIT_CONFIG_KEY_0=url.<tagged copy>/.git.insteadOf \
    GIT_CONFIG_VALUE_0=https://github.com/munch-group/munch-group-tool.git
  pixi exec --spec "copier>=9.4,<10" copier update --defaults --trust --vcs-ref <tag>
  ```

  The same variables make **copier copy** work: give the template
  as `gh:munch-group/<template>` (so `_src_path` comes out right) and map
  `https://github.com/munch-group/<template>.git` to the local checkout.
  Copier asks before overwriting files only when it has a terminal; Claude
  has none: pass every answer with `-d key=value` and `--overwrite` (or
  `--defaults`).
- **Submodules from local checkouts:** `git -c protocol.file.allow=always
  -c submodule.modules/<name>.url=<folder>/<name> submodule update --init
  modules/<name>`. Use `-c`, not `git config`: in a worktree `git config`
  writes the main checkout's config. In a worktree the submodule's git
  directory lands in the main checkout's `.git/worktrees/`; that is normal.
- **Slow commands:** a first `pixi install` of a project with many packages,
  and `pixi run release-check` (a fresh install), take 10–15 minutes on
  faststorage: run them in the background.

## Create a module (munch-group-tool)

```bash
pixi exec --spec "copier>=9.4,<10" copier copy --trust gh:munch-group/munch-group-tool <name>
```

(in a box: the same command with the `GIT_CONFIG_*` mapping from "Walls",
and `-d` answers).
Then `git init -b main`, `pixi install --all`, `pixi run test`,
`pixi run smoke`, commit, and replace the example analysis (`SCHEMA` and
`build()`, `scripts/`, `[feature.tool.dependencies]`, `analyses.yml`,
`data/`, tests, `docs/configuration.qmd` and `docs/outputs.qmd`). The
rules `build()` must follow and the pitfalls met so far are in the
template's `CLAUDE.md` (copied into every module) and in munch-group-tool's
`CLAUDE.md`. A module whose example is slow gets a small smoke
configuration (`tools/smoke-run.sh <timeout> <config>`). Software not on
conda gets an `install` target with a sha256 check (see relate). Add the
module to modules.md.

## Create an analysis project

From munch-group-project (a Copier template; questions: project_name,
description, author_name, author_email, slides, thesis — both default no):

```bash
pixi exec --spec "copier>=9.4,<10" copier copy --trust gh:munch-group/munch-group-project my-project
cd my-project && git init -b main && pixi install && pixi run test
git add -A && git commit -m "Create my-project from template"
```

**(Kasper/student)** `gh repo create munch-group/my-project --private`
outside the box, then `git remote add origin ...`, `walls push --setup URL`,
`walls push main`. In a box: the `GIT_CONFIG_*` mapping from "Walls" with
munch-group-project's URL, and `-d project_name=... -d description=...
-d author_name=... -d author_email=... -d slides=false -d thesis=false`.
Names may have capitals (relate1Kgenomes). A private repository's
"Render and Publish" jobs skip: its site would be public.

A project has: `analyses.yml` (modules to run), `modules/` (submodules),
munch-group-tool's `workflow.py`/`_gwfmodule.py`/`.gwfconf.json`, one pixi
environment (gwf, notebooks, quarto, ruff), `notebooks/`, `data/` (small
committed inputs), a Quarto book rendered into `_book` (`pixi run docs`),
tasks `add-module`, `install-envs`, `notebooks` and the shared ones;
`release-check` runs lint and test (submodules come from the local
checkout, no network). Project-specific steps: a `<name>_workflow.py` at
the root listed with `path: .` and a `tool` environment in pixi.toml (see
relate1Kgenomes); anything reusable becomes a module.

### Moving an existing project onto the template

Follow munch-group-project's README, "Moving an existing project onto the
template"; it has the full file list. In short, on a branch (a worktree if
the main checkout has uncommitted work):

1. `copier copy --trust --overwrite --vcs-ref vX.Y.Z -d ... gh:munch-group/munch-group-project .`
   (in a box with the `GIT_CONFIG_*` mapping; `--vcs-ref HEAD` and a hand
   edit of `_commit` if the tag is not local).
2. `git checkout HEAD -- analyses.yml README.md` at once: copier replaces
   analyses.yml with an empty one. Take the template's infrastructure;
   merge `pixi.toml` (keep the project's packages, channels, `tool`
   environment and Python if they need it; `version = "0.0.0"`; drop
   `osx-arm64` if R/bioconda packages fail there), `_quarto.yml` (list the
   project's notebooks as chapters: only chapters render), `.gitignore`
   (keep the project's large-data lines), `.gitattributes` (git-lfs),
   `CLAUDE.md` (the project's facts plus the template's rules). Delete or
   adapt `notebooks/example.ipynb`, `data/README.md`, `index.qmd`, and
   `LICENSE` in a private repository.
3. Remove the old template's leftovers (rename.py, global_params,
   requirements.txt, binder/, old example reports). Parent projects that
   already had munch-group-tool's gwf files have little to remove.
4. Initialise submodules from local checkouts (see "Walls"), then
   `pixi install`, `pixi run lint`, `pixi run test`, `pixi run docs`.
   Lint is in project CI and release-check: fix safe findings (imports,
   unused names, `zip(strict=False)`), and leave old notebooks to Kasper:
   he may exclude them in the project's own `lint` task
   (`ruff check . --extend-exclude notebooks/old`; ruff.toml is the
   template's). If the workflow needs git-ignored files to be defined,
   make `test/test_workflow.py` skip without them.
5. Ignore copier's after-copy message (`git init`, `gh repo create`): it is
   for new projects. Kasper merges the branch and pushes main.

## Add a module to a project

```bash
pixi run add-module <module> [vX.Y.Z]            # default: newest release
pixi run add-module <module> --from ../<module>  # in a box: from a local checkout
```

`tools/add-module.sh` adds the submodule (recording the GitHub URL even
with `--from`), checks out the release and stages it. In projects not made
from the template: `git submodule add https://github.com/munch-group/<module>.git
modules/<module>` and `git checkout vX.Y.Z` inside it. Then add the module to
`analyses.yml` (`path: modules/<module>`, `output_dir:`, its keys: see the
module's `docs/configuration.qmd`), `pixi run install-envs`,
`pixi run gwf status`, commit. Kasper runs
`walls push --setup <url> --submodule modules/<module>` once.

Connect modules with `@module:step/target:key` references in
`analyses.yml`, or by file paths when a module takes per-chromosome
`{chrom}` paths.

## Update a module in a project

```bash
cd modules/<module> && git fetch --tags && git checkout vX.Y.Z && cd ../..
pixi run install-envs && pixi run gwf status   # what reruns
git commit -am "Use <module> vX.Y.Z"
```

In a box, fetch the release commit from the sibling checkout:
`git fetch ../../../<module> main && git checkout <commit>` (`pixi run
release` printed this command with the commit). After a template update of
the module, replace the project's `workflow.py`, `_gwfmodule.py` and
`.gwfconf.json` with the module's copies.

## Releasing

The same in every repository made from a munch-group template (modules,
libraries, projects) and in the templates themselves; the scripts
(`tools/release.sh`, `release-check.sh`, `publish-release.sh`) are
identical copies.

1. On `main`, everything committed: `pixi run release <major|minor|patch|X.Y.Z> [--pre]`
   (in a template: `tools/release.sh ...`). It runs `pixi run
   release-check` in a fresh clone (module: unit tests and the smoke run;
   library: lint and tests) and commits the new version as "Release
   vX.Y.Z": in `pyproject.toml` in a library (rc written `X.Y.Z.rcN`), in
   `pixi.toml` otherwise; a template commits `VERSION`. Claude may run it
   when Kasper asks.
2. **(Kasper)** `walls push main`. The release job after the tests runs
   `tools/publish-release.sh`: if the version is newer than every tag it
   creates the tag and the GitHub release on the pushed commit, otherwise
   it does nothing. In a library the job uses TEMPLATE_UPDATE_TOKEN, so
   that the tag starts the PyPI and conda workflows.

Then check that the tag exists (**Kasper**: `gh release list --repo
munch-group/<name> --limit 3`). If the CI run of a release push failed, the
version is never tagged: a later release is newer, and CI does not go back.
A missing template tag breaks every derived repository's template update
("fatal: invalid reference: vX.Y.Z", the version in its
`.copier-answers.yml`). Fix (**Kasper**): `gh release create vX.Y.Z --repo
munch-group/<name> --target <full sha of the "Release vX.Y.Z" commit>
--title vX.Y.Z --notes "Release vX.Y.Z"`.

`tools/release.sh` (and `pixi run release`) need no network; run them once.
A second run makes a second version: undo it before pushing with
`git reset --hard HEAD~1`.

Never edit the version line or `VERSION` by hand; never make release tags
locally. Major: a configuration that worked no longer does or gives
different results; minor: new features; patch: fixes. After a release
candidate of V, a bump V already makes gives V.

## Shared files

`tools/release.sh`, `release-check.sh`, `publish-release.sh`,
`git-commit.sh` and `.github/workflows/template-update.yml` are identical
in all three templates' `project/`; the project template also shares
`workflow.py`, `_gwfmodule.py`, `.gwfconf.json` and `ruff.toml` with
munch-group-tool. Change them in munch-group-tool, copy them to
munch-group-library and munch-group-project in the same piece of work (the
latter two's Template CI `shared-files` job compares them with
munch-group-tool's main, so push munch-group-tool first), release the
templates, and let the derived repositories update.

## Template updates

Every derived repository has a "Template update" workflow that opens a
pull request each Monday at 05:17 UTC when its template has a new release
(needs the org secret TEMPLATE_UPDATE_TOKEN). To not wait (**Kasper**):
`gh workflow run template-update.yml --repo munch-group/<name>`; a run
takes a few minutes. GitHub disables schedules in repositories without
activity for 60 days. A run that fails: `gh run view --repo
munch-group/<name> --log-failed <run id>` (the log first prints the
step's script; the error is at the end). After merging, Kasper runs
`walls fetch --folder <name> main` for each local checkout and the bundle
is merged in the box (see "Walls"). By hand: `copier update` (see "Walls"
for the box), resolve conflicts keeping the repository's own text and
settings and taking the template's for template-owned files, then
`pixi install --locked --all`, `pixi run test`, commit.

## Shared pixi tasks

Same name, same meaning in modules, libraries and projects: `test`, `lint`
(ruff), `format`, `docs` (render the site: a module's `docs/` into
`docs/_build`, a library's API reference and site into `docs/_build`, a
project's Quarto book into `_book`; all deploy to GitHub Pages from Actions,
no gh-pages branch), `notebooks` (rerun notebooks in place: a library's doc
notebooks, a project's `notebooks/`), `commit` (commit staged
changes with a Claude-written message; in a walls box it prints the
`walls push` command), `release-check`, `release`. Modules add `smoke` and
`install-envs`; projects add `add-module`, `install-envs`. Module CI does
not run lint, so existing modules have lint warnings (mostly `zip()`
without `strict=`); fix them only with care. Project CI and project
release-check do run lint.

## Docs

Each repository's Quarto site is built by its "Render and Publish" workflow
on pushes to main and deployed to GitHub Pages as a workflow artifact (no
`gh-pages` branch). Once per repository the Pages source must be "GitHub
Actions": `gh api -X POST repos/munch-group/NAME/pages -f build_type=workflow`
(or `-X PUT` if Pages already exists). Sites are at
`https://munch-group.github.io/NAME/`. A module with its own docs layout
(itrails: a book at the root, output `_book`) keeps its own workflow.
Projects deploy only when public (the jobs check
`github.event.repository.private`).

## Module catalogue

`references/modules.md` is generated from each module's `module.yml`
(summary, tasks, status, inputs, outputs, settings, notes) and the version
in its `pixi.toml`: `pixi exec --spec pyyaml --spec python python
scripts/build_catalogue.py <module checkouts...>`. Rebuild it after a module
release or a new module.

## project-guide

The guide for newcomers (munch-group/project-guide, a Quarto book). Its
README ("Keeping it current") is the authority; in short:

**Update it in the same piece of work** when you change any of these (along
with the template's README and this skill, which describe the same
things), and say which page you updated (or that none needed it) when you
report:

| Change | Pages (`guides/`) |
|---|---|
| a template's layout, copier questions, pixi tasks or creation commands | start_project, daily_routines, workflows, notebooks, quarto, templates |
| the release or template-update procedure | daily_routines |
| a new, renamed or retired module, or a module's purpose | templates |
| how Claude Code, walls boxes or this skill are used | claude_code |
| GenomeDK: partitions, login, storage, backup | genomedk, cluster_setup |
| laptop software: VS Code extensions, pixi install, VPN | laptop_setup, cluster_access |

Not a trigger: changes inside one module or project, bug fixes that keep
commands the same, template internals the guide does not describe.

- Link to a template's README instead of repeating it.
- Each page has `verified: YYYY-MM-DD` in its front matter, shown at the
  top: set it only after checking the whole page against the current setup.
  The weekly "Check the guide" workflow flags pages older than six months,
  checks links, and creates a repository from each template with the
  guide's commands.
- GenomeDK facts go on genomedk.qmd; check what you can on the cluster
  (`sinfo`), mark the rest *(to confirm)*.
- Render with `pixi exec --spec "quarto>=1.7" quarto render --to html`
  and fix warnings.
