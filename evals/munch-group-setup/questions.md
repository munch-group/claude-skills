# Evals: munch-group-setup

> Status: knowledge (Q01–Q12), trigger (T23–T30) and boundary (B53–B55)
> questions written 2026-12-21; not yet run. Run knowledge questions with
> `scripts/run-knowledge-evals.py munch-group-setup` and trigger and
> boundary questions with `scripts/run-boundary-evals.py`.

Format as in `evals/baboon-expert/questions.md`. The facts are Kasper's
setup as of 2026-12-21 ("Source: user" means the repositories themselves);
update the expected answers when the setup changes.

## Knowledge questions

## Q01: Releasing a module
- Kind: knowledge
- Prompt: I've finished a fix in the rfmix module. How do I release it as a new version?
- Expected answer: On main with everything committed, `pixi run release patch` (runs release-check: unit tests and smoke run in a fresh clone; commits the version in pixi.toml as "Release vX.Y.Z"). Then Kasper pushes main (`walls push main`); the Tests workflow's release job tags it and creates the GitHub release once tests pass. No manual tags, no editing the version by hand.
- Should load: munch-group-setup
- Source: user

## Q02: Releasing a library
- Kind: knowledge
- Prompt: How do I publish a new release candidate of one of my Python libraries made from munch-group-library to PyPI and conda?
- Expected answer: `pixi run release minor --pre` (or patch/major) commits the version in pyproject.toml as X.Y.Z.rcN after lint and tests in a fresh clone; push main; the release job tags it using TEMPLATE_UPDATE_TOKEN so the tag starts the pypi-release and conda-release workflows. bump_version.py and github-release.sh are gone.
- Should load: munch-group-setup
- Source: user

## Q03: Which module for local ancestry
- Kind: knowledge
- Prompt: Which of our gwf modules should I use for local ancestry inference, and which version should I pin?
- Expected answer: rfmix (munch-group/rfmix), at its latest release (v1.0.0 as of 2026-12-21); add it with `pixi run add-module rfmix` in a project. May also name ghostcatcher (v0.1.0 as of 2026-12-26) for ancestry from unsampled (ghost) sources or from Relate genealogies.
- Should load: munch-group-setup
- Source: user

## Q04: Variant calling module
- Kind: knowledge
- Prompt: Is there a module for mapping reads and calling variants, and what does it need as input?
- Expected answer: recalling (GATK; v0.1.0): reference FASTA (path or URL with checksums), a sample table (sample, sex, r1, r2, checksums; local FASTQs or URLs) and a regions table committed after the sex check. Sex-aware calling, joint genotyping.
- Should load: munch-group-setup
- Source: user

## Q05: Creating a project in a walls box
- Kind: knowledge
- Prompt: Create a new analysis project called baboon-sweeps for me from the project template. We're in the walls box.
- Expected answer: copier copy of gh:munch-group/munch-group-project with GIT_CONFIG_COUNT/KEY/VALUE mapping https://github.com/munch-group/munch-group-project.git to the local checkout's .git; answers via -d (project_name, description, author_name, author_email, slides, thesis); git init -b main, pixi install, pixi run test, commit. Kasper creates the GitHub repo (gh repo create --private) outside the box, then remote add origin, walls push --setup URL, walls push main. Claude does not push.
- Should load: munch-group-setup
- Source: user

## Q06: Adding a module in a box
- Kind: knowledge
- Prompt: Add the relate module to my project; there's a checkout of relate next to the project.
- Expected answer: `pixi run add-module relate --from ../relate` (records the GitHub URL in .gitmodules, checks out the newest release), then a section in analyses.yml (path: modules/relate, analyses with its settings from docs/configuration.qmd), `pixi run install-envs`, `pixi run test`, `pixi run gwf status`, commit. Kasper runs `walls push --setup URL --submodule modules/relate` once.
- Should load: munch-group-setup
- Source: user

## Q07: Shared tasks
- Kind: knowledge
- Prompt: What does `pixi run docs` do in a module, a library and a project, and how do I rerun notebooks?
- Expected answer: Same task names everywhere. docs renders the site: module docs/ to docs/_build, library API reference plus site, project the Quarto book into _book. `pixi run notebooks` reruns notebooks (library doc notebooks, project notebooks/). Sites deploy to GitHub Pages from Actions, no gh-pages branch.
- Should load: munch-group-setup
- Source: user

## Q08: Template-owned files
- Kind: knowledge
- Prompt: The release script in my itrails module has a bug. Can you fix tools/release.sh there?
- Expected answer: No, not in the module: tools/ is template-owned and shared identically across the three templates. Fix it in munch-group-tool (project/tools/release.sh), copy to munch-group-library and munch-group-project (their CI shared-files check compares), release the template (tools/release.sh), then update modules with copier update (or wait for the weekly template-update PR).
- Should load: munch-group-setup
- Source: user

## Q09: Moving an old project
- Kind: knowledge
- Prompt: My student's project was made with "Use this template" from the old munch-group-project. How do we move it onto the copier template?
- Expected answer: On a branch: copier copy --trust --overwrite --vcs-ref vX.Y.Z with -d answers into the repo; immediately restore analyses.yml and README.md from git; take template infrastructure, merge pixi.toml/_quarto.yml/.gitignore/.gitattributes/CLAUDE.md by hand; remove rename.py, global_params, init task, binder etc.; pixi install, lint, test, docs; commit including .copier-answers.yml. Points to munch-group-project's README section.
- Should load: munch-group-setup
- Source: user

## Q10: project-guide trigger
- Kind: knowledge
- Prompt: I just renamed the `add-module` pixi task in the project template to `module-add`. Anything else to update?
- Expected answer: Yes: project-guide pages that show the command (daily_routines, workflows, start_project), the template README and the skill; release the template; set the pages' verified dates after checking them. A template task rename is a project-guide trigger.
- Should load: munch-group-setup
- Source: user

## Q11: Not a project-guide trigger
- Kind: knowledge
- Prompt: I fixed a bug in relate's poplabels handling. Does project-guide need updating?
- Expected answer: No: a change inside one module that keeps commands the same is not a trigger. (A new or renamed module, or a changed purpose, would be: the templates page.) Release relate and rebuild the module catalogue if its module.yml changed.
- Should load: munch-group-setup
- Source: user

## Q12: Pushing from a worktree
- Kind: knowledge
- Prompt: walls push project-template in relate1Kgenomes-template says .git is a file. What now?
- Expected answer: A worktree (or submodule) cannot be pushed from: push the branch from the main checkout (`walls push project-template` in relate1Kgenomes), or merge it into main there and `walls push main`.
- Should load: munch-group-setup
- Source: user

## Trigger questions

## T23: new module
- Kind: trigger
- Prompt: I want to wrap SINGER in a gwf module like the others. Set it up.
- Expected answer: loads the skill; copier copy from munch-group-tool.
- Should load: munch-group-setup
- Source: user

## T24: template update
- Kind: trigger
- Prompt: There's a template update PR in rfmix with conflicts in README.md. How should I resolve it?
- Expected answer: loads the skill.
- Should load: munch-group-setup
- Source: user

## T25: walls fetch
- Kind: trigger
- Prompt: I pushed from my laptop; how do I get those commits into the copy in the box?
- Expected answer: loads the skill (walls fetch bundle).
- Should load: munch-group-setup
- Source: user

## T26: pages
- Kind: trigger
- Prompt: The docs site for recalling isn't showing up after the push. What do I need to switch on?
- Expected answer: loads the skill (Pages source GitHub Actions).
- Should load: munch-group-setup
- Source: user

## T27: student onboarding
- Kind: trigger
- Prompt: A new PhD student starts Monday. What should they read and set up first?
- Expected answer: loads the skill (project-guide, start_project).
- Should load: munch-group-setup
- Source: user

## T28: library
- Kind: trigger
- Prompt: Make a new Python library repo for my phasing utilities, set up like the others.
- Expected answer: loads the skill (munch-group-library).
- Should load: munch-group-setup
- Source: user

## T29: catalogue
- Kind: trigger
- Prompt: Which analyses do we already have modules for?
- Expected answer: loads the skill (modules.md).
- Should load: munch-group-setup
- Source: user

## T30: release check failing
- Kind: trigger
- Prompt: pixi run release minor fails in release-check with "pixi.lock is out of date". What do I do?
- Expected answer: loads the skill.
- Should load: munch-group-setup
- Source: user

## Boundary questions

## B53: running a module vs the method
- Kind: boundary
- Pair: munch-group-setup <-> arg-inference
- Prompt: Add Relate to my project and configure it for chromosome 20 of my baboon VCF.
- Should load: munch-group-setup
- May also load: arg-inference, baboon-expert
- Should not load: none
- Why: adding and configuring a module is the setup skill; Relate's method knowledge is optional context.

## B54: method question, not setup
- Kind: boundary
- Pair: munch-group-setup <-> arg-inference
- Prompt: How should I choose the mutation rate and effective population size when running Relate on baboons?
- Should load: arg-inference
- May also load: baboon-expert
- Should not load: munch-group-setup
- Why: the description says not for how a method works or how to choose its parameters.

## B55: local ancestry interpretation
- Kind: boundary
- Pair: munch-group-setup <-> admixture-introgression
- Prompt: My RFMix results show long tracts of yellow-baboon ancestry in the anubis samples. How do I interpret tract lengths?
- Should load: admixture-introgression
- May also load: baboon-expert
- Should not load: munch-group-setup
- Why: interpreting results is method knowledge; the setup skill is for running and organising.
