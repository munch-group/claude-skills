# claude-skills: working notes

Skills for population and evolutionary genomics, uploaded to claude.ai
(Plugins → Add → Upload plugin) and used locally. See README.md for layout,
validation (`scripts/validate.py --strict`), packaging (`scripts/package.sh`)
and the eval runners.

## Rules

- **Copyrighted full texts never go in the repo; only Kasper's own
  structured summaries do.** `private/`, `new-pdfs/`, `extra-pdfs/`,
  `vervet-pdfs/`, `*.pdf` and `fulltext/` are git-ignored. Check
  `git diff --cached --name-only` before every commit.
- Citations: Author-Year (two authors, else "et al."), linked to the DOI.
- Run Python on downloaded or untrusted files with `python3 -I`.
- Do not push from the walls box; Kasper pushes with `walls push main`.
- Commits end with `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Do not commit `claude.sh` (not ours).
- Tell Kasper before using sub-agents (he usually says yes).

## Status (2026-12-19)

### Where the latest work is

This folder (`/home/kmt/claude-skills`) has everything: c95ee8d was merged
from the old folder `/home/kmt/_claude-skils` on 2026-12-19, and the
git-ignored `curation/*/private/` folders were copied over. c95ee8d is not
pushed yet.

### baboon-expert: done

87 summaries, two check passes (`curation/baboon-expert/spotcheck-2026-12-18.md`),
gazetteer, evals (knowledge with skill 14/18 by grader, about 16/18 on
reading; routing 15/15 boundary tests, trigger tests all pass after the
description change). Tested on claude.ai by Kasper: works.

### vervet-expert: built, partly tested (commit c95ee8d, not pushed)

Mirrors baboon-expert for genus *Chlorocebus*. Scope chosen: population
genomics, phylogeny, hybridisation, colony and Caribbean/island
populations, ranges, morphology, life history; no biomedical/SIV
immunology, no Vero cells, no methylation.

- 56 papers in `curation/vervet-expert/papers.tsv`; **20 summarised**
  (all with open full text), checked by two independent agents
  (`curation/vervet-expert/check-2026-12-18.md`: 1 factual error, 13 minor,
  7 clean; overview had 2 errors, fixed).
- Overview (`overview.src.md` → `render_overview.py`), papers index
  (`build_papers_md.py`, lists the 36 unsummarised papers), glossary,
  SKILL.md (description 1005/1024 chars).
- Gazetteer: 45 areas, 174 sites, 356 mentions. Pipeline in
  `curation/vervet-expert/`: `sites/raw_mentions.tsv` + `named_mentions.tsv`
  + `areas.tsv` → `geocode_areas.py` → `build_localities.py` →
  `add_site_lines.py`. `corrections.tsv` keys rows by code, name, or
  `name@lat`; 10 published coordinate errors excluded.
- Validates; `dist/vervet-expert.zip` 109 KB, no private files.
- Evals in `evals/vervet-expert/questions.md`: Q01–Q14 knowledge,
  T13–T22 triggers, B50 and B52 boundary; B49 is in the baboon file and
  B51 in admixture-introgression; all indexed in `evals/BOUNDARIES.md`.
- Routing: all 26 pass. B49–B52, T13 and baboon triggers T01–T12 on
  2026-12-18; T14–T22 (errored then at the usage limit) rerun
  2026-12-20, 9/9.
- Knowledge evals (2026-12-20): grader 10/14 with skill, 5/14 without;
  on reading about 13–14/14 on facts (the partials are mostly key items the
  question doesn't ask). Two bad DOI links (Q03, Q07) led to a stricter
  citation rule in both SKILL.md files and a citation check in
  `run-knowledge-evals.py` (9a65da9); Q03/Q07 reruns ×3: links all correct.
  Q03 and Q07 expected answers fixed (both 17% figures; SNP panels
  optional); reruns ×2: Q07 2/2 correct, Q03 1 correct, 1 partial (left
  out the Nevis figure).

## Next steps

1. Done: c95ee8d and the private folders are in this folder.
2. Done 2026-12-20: errored routing tests T14–T22 rerun, 9/9 passed.
3. Done 2026-12-20: vervet knowledge evals (see above).
4. Kasper: `walls push main`, then upload `dist/vervet-expert.zip` and
   re-upload `dist/baboon-expert.zip` (citation rule changed).
5. More vervet summaries need PDFs: `curation/vervet-expert/needed-pdfs.md`
   (paywalled list plus six free-to-read PMC papers and three OA papers the
   publishers block for scripts). Kasper puts PDFs in `vervet-pdfs/`;
   summarise, check, add to gazetteer, rerun `build_papers_md.py`,
   `render_overview.py`, and update the overview's Gaps section.
6. Gazetteer gaps: Svardal 2017 Supplementary Data 1 and Warren 2015
   Table S14 (sampling localities) were not available.
7. A macaque skill was mentioned once by Kasper and then dropped; not
   pending unless he asks.
8. Pending from before: rerun the two-skill boundary tests with
   `--repeat 3` (see `evals/BOUNDARIES.md`, end).
