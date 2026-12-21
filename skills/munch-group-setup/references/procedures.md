# Procedures

Commands marked **(Kasper)** run on the host, not in the walls box: give
them to Kasper instead of running them. Run every `gh` command outside the
repository folder, with `--repo munch-group/<name>`.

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
- **copier update** cannot reach GitHub either. Point the template URL at
  the sibling checkout with git configuration in the environment (the URL
  must include `.git`):

  ```bash
  export GIT_CONFIG_COUNT=1 \
    GIT_CONFIG_KEY_0=url.<folder>/munch-group-tool/.git.insteadOf \
    GIT_CONFIG_VALUE_0=https://github.com/munch-group/munch-group-tool.git
  pixi exec --spec "copier>=9.4,<10" copier update --defaults --trust --vcs-ref <tag or commit>
  ```

  An untagged commit is recorded as e.g. `v1.0.0-2-ge4e5897`; when it is a
  release commit CI will tag, set `_commit: vX.Y.Z` by hand.

## Create a module (munch-group-tool)

```bash
pixi exec --spec "copier>=9.4,<10" copier copy --trust gh:munch-group/munch-group-tool <name>
```

(in a box: from the sibling checkout, `copier copy --vcs-ref <tag> <folder>/munch-group-tool <name>`,
then set `_src_path: gh:munch-group/munch-group-tool` in `.copier-answers.yml`).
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

TODO (munch-group-project is becoming a Copier template). Until then, copy
the shape of relate1Kgenomes or baboon-itrails: `analyses.yml`,
`modules/`, `workflow.py` and `_gwfmodule.py` from munch-group-tool,
`.gwfconf.json` with `use_spec_hashes: true`, pixi.toml with gwf and
pyyaml, tests that the workflow defines.

## Add a module to a project

```bash
git submodule add https://github.com/munch-group/<module>.git modules/<module>
cd modules/<module> && git checkout vX.Y.Z && cd ../..
```

In a box, clone from the sibling checkout instead and keep the GitHub URL
for others: `git -c protocol.file.allow=always submodule update` after
setting `submodule.modules/<module>.url` to the sibling path, then set it
back to the GitHub URL and `git submodule sync`. Then add the module to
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

Same in modules and templates (TODO: munch-group-library and
munch-group-project are moving to it).

1. On `main`, everything committed: `pixi run release <major|minor|patch|X.Y.Z> [--pre]`
   (in a template: `tools/release.sh ...`). In a module it runs
   `pixi run release-check` (unit tests and the smoke run in a fresh clone)
   and commits the new version in `pixi.toml` ("Release vX.Y.Z"); in a
   template it commits `VERSION`. Claude may run it when Kasper asks.
2. **(Kasper)** `walls push main`. The release job after the tests runs
   `tools/publish-release.sh`: if the version is newer than every tag it
   creates the tag and the GitHub release on the pushed commit, otherwise
   it does nothing.

Never edit the version line or `VERSION` by hand; never make release tags
locally. Major: a configuration that worked no longer does or gives
different results; minor: new features; patch: fixes. After a release
candidate of V, a bump V already makes gives V.

## Template updates

Every derived repository has a "Template update" workflow that opens a
pull request each Monday when its template has a new release (needs the
org secret TEMPLATE_UPDATE_TOKEN). By hand: `copier update` (see "Walls"
for the box), resolve conflicts keeping the repository's own text and
settings and taking the template's for template-owned files, then
`pixi install --locked --all`, `pixi run test`, commit.

## Docs

Each repository's Quarto site is published by its "Render and Publish"
workflow on pushes to main. TODO: moving from the gh-pages branch to GitHub
Pages deployed from Actions artifacts.

## project-guide

TODO: the list of changes that require a project-guide update is being
written. So far: changes to the project template's layout, tasks or
creation steps; changes to the release or template-update procedure;
changes to how Claude Code and walls are used.
