# Claude skills for population and evolutionary genomics

A set of Claude skills for research in population and evolutionary genomics.
Each skill is packaged as a ZIP for upload to a Claude account and can be
symlinked into `~/.claude/skills/` for use in Claude Code.

The skills hold what a strong general model is likely to lack or get wrong
(the user's notation, current tool versions and pitfalls, benchmark
results, the user's own methods), not textbook material.

## Skills

| Skill | Scope |
|---|---|
| `coalescent-theory` | WF/Moran, coalescent, structured coalescent, ARGs, SMC/SMC', ILS, fixation probabilities. Derivations and notation, not software. |
| `phase-type-coalescent` | Subintensity matrices, moments, Laplace transforms, SVGD inference, Phasic conventions. |
| `arg-inference` | Relate, tsinfer/tsdate, SINGER, ARGweaver, Threads, tskit, accuracy benchmarks. |
| `demographic-inference` | PSMC/MSMC2, SMC++, moments/dadi, fastsimcoal2; recombination maps from population or pedigree data. |
| `admixture-introgression` | f-statistics/qpAdm, local ancestry (incl. the tree-sequence LAI method), archaic segments; methods only, including running them on X data. |
| `simulation` | msprime, SLiM, stdpopsim. |
| `sex-chromosome-evolution` | Drive and X/Y conflict as evolution, ampliconic gene family evolution, X-linked sweeps, X/A diversity and ancestry (incl. sex-biased introgression). |
| `meiosis-spermatogenesis` | Cell biology of meiosis and male germline development: recombination mechanism, MSCI/PSCR, stage-specific expression, testis atlases. |
| `sperm-chromatin` | Histone-to-protamine transition, protamines, retained histones, sperm nuclear organisation, protamine evolution. |
| `baboon-expert` | Literature base on wild baboons (Papio): overview, glossary, one structured summary per paper. |
| `vervet-expert` | Literature base on vervets and African green monkeys (Chlorocebus): same structure as baboon-expert. |
| `munch-group-setup` | Kasper's repository setup: the three Copier templates, the gwf module catalogue (generated from module.yml), projects, releases, template updates, Pages, project-guide, walls boxes. |

The `description` in each `SKILL.md` decides when Claude loads the skill.
Each ends with "Not for X (use other-skill)" lines where skills border on
each other. The boundaries follow one rule: what is known or why it
happens goes to the subject skill (biology, taxon); how to compute or
derive it goes to the method or theory skill. Germline gene families each
have one owning skill, listed in `shared/conventions.md`.

## Layout

```
skills/<name>/
    SKILL.md                 frontmatter (name, description) + body
    references/              longer material, loaded only when needed
        conventions.md       symlink to shared/conventions.md
    summaries/               baboon-expert, vervet-expert: one file per paper (see TEMPLATE.md)
shared/conventions.md        notation and terminology used across skills
evals/<name>/questions.md    test questions with known answers
evals/BOUNDARIES.md          index of routing tests between neighbouring skills
scripts/
    validate.py              check all or selected skills
    package.sh               build dist/<name>.zip
    install-local.sh         symlink skills into ~/.claude/skills/
    run-boundary-evals.py    run the routing tests (boundary and trigger) through claude -p
    run-knowledge-evals.py   answer and grade knowledge questions, with and without skills
    eval_isolation.py        keeps skills from outside the repo out of eval sessions
dist/                        build output (git-ignored)
```

### Shared conventions

A skill only sees files inside its own folder, both in the ZIP and when
installed. So `shared/conventions.md` is linked into every skill as
`references/conventions.md` with a relative symlink. Edit the file in
`shared/`; `package.sh` follows the symlink and stores the real file in each
ZIP, and the local symlink install sees it directly. For a new skill:

```
mkdir -p skills/NAME/references
ln -s ../../../shared/conventions.md skills/NAME/references/conventions.md
```

## Workflow

1. Edit `skills/<name>/SKILL.md` and add files under `references/`. Link
   every reference file from `SKILL.md` with a relative path and say when to
   read it.
2. Validate: `scripts/validate.py [name ...]`
3. Try it locally: `scripts/install-local.sh [name ...]`, then start a new
   Claude Code session. Edits show up without reinstalling, since the
   install is a symlink. Remove with `scripts/install-local.sh --uninstall`.
4. Check it with the questions in `evals/<name>/questions.md`, with and
   without the skill. After changing any description, rerun the routing
   tests in `evals/BOUNDARIES.md`: each prompt lists which skills must,
   may and must not load. Tests marked ⚠ cover boundaries not yet decided.
   Run them with `scripts/run-boundary-evals.py` (all, or e.g. `B03 B24`,
   `--pair sperm-chromatin`, `--repeat 3`, `--model sonnet`, `--list`).
   Each prompt is a fresh `claude -p` session that sees all skills in
   `skills/` and may use only the Skill tool; the runner records which
   skills loaded and judges them. Results go to `evals/results/`
   (git-ignored). Sessions run on whatever Claude Code is signed in with;
   on a subscription they count toward usage limits. The dollar figure the
   runner prints is Claude Code's API-equivalent estimate, not a charge
   (a full run is roughly $15–20 equivalent on Opus). Trigger questions
   (`## Tnn`, same format) run the same way: `--pair trigger`.
   Knowledge questions (`## Qnn`) run with
   `scripts/run-knowledge-evals.py <name>`: each is answered twice, in a
   session that sees all skills and one that sees none (tools: Skill,
   Read, Grep, Glob), and a second model call grades each answer against
   the expected answer as correct, partial or wrong. Read the answers in
   the results JSON before trusting the grades. Both runners keep skills
   from outside the repo out of the sessions, including a copy of a skill
   uploaded to claude.ai that syncs back into Claude Code
   (`--allow-outside-skills` turns this off).
5. Package: `scripts/package.sh [name ...]` writes `dist/<name>.zip`, with
   the skill folder as the root inside the ZIP. Use `--strict` to refuse
   skills that still have warnings, such as TODO markers.
6. Upload the ZIP in Claude: Plugins in the sidebar (or claude.ai/plugins)
   → Add → Upload plugin. The skill then appears under Your plugins.
   Skills that run scripts need code execution on (Settings →
   Capabilities, "Create and edit files").

### What validate.py checks

- `name`: lowercase letters, digits and hyphens; at most 64 characters; no
  "claude" or "anthropic"; same as the folder name.
- `description`: 1–1024 characters, no XML tags.
- Frontmatter holds only `name` and `description`.
- Files referenced from `SKILL.md` (markdown links, and backtick-quoted
  paths such as `references/x.md`) exist inside the skill folder. A missing
  file on a line marked TODO is a warning; otherwise an error.
- The folder is under 30 MB uncompressed (symlinks followed).
- No PDFs, e-books or `fulltext/`/`private/` folders inside a skill.
- Warning: the body still has TODO markers.

It uses PyYAML if installed and otherwise a small built-in parser, so it
runs on plain Python 3.9+.

## Copyright

Full texts of papers never go in the repo: no PDFs, no pasted article text.
Only the user's own structured summaries do. `.gitignore` excludes PDFs,
e-books and any folder named `fulltext/`, `fulltexts/` or `private/`, and
`validate.py` refuses to package a skill that contains them (`.gitignore`
alone would not stop them from going into a ZIP).
