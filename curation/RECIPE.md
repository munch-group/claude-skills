# Recipe: building a taxon expert skill

How `baboon-expert` (*Papio*, 87 summaries) and `vervet-expert`
(*Chlorocebus*, 20 summaries) were built, written so that the next one
(e.g. a macaque or gelada skill) can follow the same steps. "NAME" below
is the skill name (`<taxon>-expert`) and `C=curation/NAME`.

The scripts are still per-skill copies (see "Script differences" at the
end). For now, start a new skill by copying `curation/vervet-expert/`,
which is the more general of the two, and editing the config values listed
there.

## Rules that apply throughout

- **No full texts in the repo.** PDFs, article text, XML and supplements
  go only in `$C/private/` (git-ignored). The repo gets our own structured
  summaries and the facts taken from them (coordinates, sample sizes).
  Run `git diff --cached --name-only` before every commit.
- Run Python on downloaded files with `python3 -I`. PDF and supplement
  conversion needs a venv with pypdf, pdfminer.six, python-docx, openpyxl,
  xlrd, python-pptx (`~/.venvs/curation/bin/python`).
- Citations: Author-Year (two authors, else "et al."), linked to the DOI.
- Kasper decides the scope and approves the paper list before anything
  is summarised. Ask him before using sub-agents.
- Don't push from the walls box; Kasper runs `walls push main`.

## Kasper's decisions

| Step | Decision | Examples |
|---|---|---|
| 0 | Scope: which topics are in and out | vervet: population genomics, phylogeny, hybridisation, colony and island populations, ranges, morphology, life history; **out**: SIV immunology, Vero cells, methylation. baboon: no functional genomics or methylation |
| 2 | Approve the paper list (core and maybe) | baboon: 55 core + 25 of 26 maybe + 10 from his PDF folder |
| 3 | Which paywalled papers to get PDFs for | `needed-pdfs.md` |
| 8 | Neighbouring skills and the "Not for" lines | which skill owns "how to run qpAdm on vervet data" |
| 10 | Test on claude.ai and decide it is done | baboon: tested, works |

## Steps

### 0. Scope

Agree with Kasper on the genus, the taxonomy the skill will use (e.g. the
six-species scheme for both *Papio* and *Chlorocebus*) and the topics in
and out. Write the scope in the header of the candidate list.

### 1. Collect candidates (`collect.py`)

PubMed E-utilities searches → `$C/candidates.tsv` (pmid, year, first and
last author, journal, doi, pmc, which queries hit, title). Queries:

- `P`: genus names, common names and old synonyms (vervet: "African green
  monkey", grivet, malbrouck, *Cercopithecus aethiops*).
- `TOPIC`: the in-scope terms.
- `topic-title`, `species` (every binomial and common name) and extra
  queries for special subjects (vervet: `caribbean`).
- `author:` queries for the field's main authors.
- `NOT` terms for the excluded topics (vervet: Vero cells).

Also ask Kasper whether he has a folder of PDFs: the papers in it go on
the list too.

### 2. Screen and select (`screen.tsv` → `selection.tsv`)

Read titles (and abstracts where unclear) and sort the candidates into
sections (A reviews, B genomes, C mtDNA/Y, …) with status core or
maybe, a one-line content note and a slug `firstauthor-year-keyword`.
`selection.tsv`: pmid, section, status, slug, note. Show Kasper the list
as a markdown table grouped by section (baboon: `candidates.md`) and get
approval. Record the approval date and any changes in the list header.

### 3. Registry and full texts

1. `make_registry.py` → `$C/papers.tsv` (slug, cite, doi, pmid, pmcid,
   journal, content, section, status, title) from PubMed esummary. Check
   the Author-Year labels by eye: PubMed names authors oddly (particles
   such as "van der", group authors, old papers): fix them in `FIX`.
2. `oa_lookup.py` → `oa_copies.tsv`: OpenAlex legal open copies for
   papers without a PMCID.
3. `fetch_texts.py` → `private/<slug>.txt` (+ `sources.tsv`). Order of
   preference: Kasper's PDF at `private/<slug>.pdf`, then Europe PMC XML,
   then the open copy. Kasper's PDFs arrive in `vervet-pdfs/` etc. with
   any file name: match each to its slug by DOI or title **by hand** and
   copy it to `private/<slug>.pdf` (no script does this yet).
4. Write `$C/needed-pdfs.md`: papers with no text, split into core and
   maybe, with DOI and slug. Name separately the papers that are free to
   read but that the publisher blocks for scripts, and PMC papers that are
   outside the OA subset: Kasper can download those in a browser.
5. Supplements (needed for sampling localities): `fetch_supp.py SLUG…`
   (PMC OA packages) → `supp_to_text.py`; `xml_tables.py` prints tables
   from the JATS XML.

Expect a third or more of a list to need PDFs (vervet: 36 of 56 had none
yet).

### 4. Summaries

One file per paper, `skills/NAME/summaries/<slug>.md`, from
`summaries/TEMPLATE.md` (copy and edit the genus name, species scheme and
curation path). Fields: Citation, DOI, Species, Population / site, Sites
(generated, step 6), Data, Methods, numbered Main findings, Caveats /
notes, Topics, Source read, Summary written.

- Write in our own words; quote at most short phrases. Numbers exactly as
  in the paper, with units.
- Don't give page numbers you haven't checked (they were dropped from the
  baboon summaries for this reason, 3280430).
- Note inconsistencies inside a paper as "(our note)", and disagreements
  with other summaries by slug.
- Say when the source was a preprint or author manuscript, or abstract
  only.
- Work in batches of about 13 papers and commit each batch (baboon history
  shows the rhythm). Read long papers with `show.py SLUG` (baboon), which
  joins lines and shortens Methods.

### 5. Check the summaries against the texts

Use independent sub-agents (ask Kasper first). Give each the summaries
and the `private/` texts, **not** our view of what is wrong. Each checks
every claim, plus every overview and glossary sentence that cites its
papers. Re-check every flagged item against the text yourself before
fixing, because agents also make mistakes. Write `$C/check-YYYY-MM-DD.md`:
per-summary verdict (error / minor / clean) and what was fixed. Agent
reports that contain quotes stay in `private/`.

- vervet: two agents over all 20 summaries → 1 error, 13 minor, 7 clean;
  2 errors in the overview.
- baboon: a seeded random sample of 18, plus the 3 papers the overview
  relies on most, then a second pass over the remaining 66.

Expect about one factual error per 10–20 summaries; the overview collects
errors too.

### 6. Locality gazetteer

Inputs in `$C/sites/`:

| File | What | How it is made |
|---|---|---|
| `raw_mentions.tsv` | paper × site: code, name, country, lat, lon, precision, source table, taxon, n, note | from tables and supplements. baboon: `build_sites.py` (one parser per paper's table); vervet: no script, taken from the tables (`xml_tables.py`, `supp_to_text.py`). Coordinates as published, with only text-extraction artefacts fixed |
| `named_mentions.tsv` | places named without coordinates → target locality id | by hand |
| `areas.tsv` | parks, field sites, colonies: id, name, kind (area/captive), country, Wikidata query, regex that claims sites by name, aliases, note | by hand |
| `corrections.tsv` | published coordinate errors: `exclude_coords` or `unparent`, keyed by code, name or `name@lat` | by hand, from the QC report |
| `area_coords_manual.tsv` | checked coordinates that override Wikidata | by hand |

Then: `geocode_areas.py` (Wikidata, cached) → `build_localities.py` →
read `sites/qc_report.md` (far-off area points, sites in the wrong
country, sign errors) → add corrections → rebuild → `add_site_lines.py`
(writes the Sites line in every summary). Outputs in
`skills/NAME/references/`: `localities.tsv`, `locality-mentions.tsv`.
Copy `localities.md` and `scripts/geo.py` from the last skill and edit the
genus names and example places.

Published coordinates are often wrong: swapped columns, a dropped minus
sign, one paper's error copied into the next (vervet: 10 excluded; the
Gashaka error in Haus et al. 2013a and b). Every exclusion gets a note
saying what is wrong.

Gaps to note: supplements that couldn't be got (vervet: Svardal 2017 SD1,
Warren 2015 Table S14).

### 7. Overview, paper index, glossary

- `$C/overview.src.md` → `render_overview.py` →
  `references/overview.md`. In the source, `{slug}` stands for a citation;
  the renderer takes Author-Year and DOI from the summary and adds a/b
  for clashes, so links never drift. Numbered sections by theme, a
  "Scaling assumptions" section (mutation rate, generation time per
  paper) and a final **Gaps** section (what isn't summarised yet). Only
  claims from summaries; give both sides where papers disagree.
- `build_papers_md.py` → `references/papers.md`: summaries by theme
  (taxa, data, one-line content) plus the "Not yet summarised" list from
  `papers.tsv`. (baboon's papers.md was written by hand.)
- `references/glossary.md`: taxa and synonyms, clade labels, terms,
  resources. Mark mappings no paper states as *(inferred)*. Places go in
  the gazetteer, not here.

### 8. SKILL.md

Start from `skills/vervet-expert/SKILL.md`. Its sections: ground rules
(answer from summaries, say when nothing covers it, cite, pass on
caveats), a "where to look" table, **traps that often matter** (naming
confusions, mtDNA ≠ species, disputed trees, dating assumptions,
preprints, important missing papers), localities, summaries, files.

The description (≤ 1024 characters; vervet uses 1005) decides routing:

- list the taxa by every name users will type, the main topics, the
  famous sites and resources;
- say "Use when …";
- end with "Not for" lines naming the neighbouring skills (the other
  taxon skills; admixture-introgression, demographic-inference,
  arg-inference, simulation for "how to run a method"; the excluded
  topics).

Rule from README: what is known goes to the subject skill, how to compute
it goes to the method skill. Add "Not for NAME" lines to the neighbours'
descriptions too.

Set up the folder: `mkdir -p skills/NAME/references` and the
conventions symlink (README, "Shared conventions"). Add the skill to the
README table.

### 9. Evals

In `evals/NAME/questions.md` (format as in `evals/baboon-expert/`):

- **Q (knowledge)**, about 14–18: each answerable only from the
  summaries, with the expected answer and source slugs and DOIs. Include
  questions where papers disagree, and where the answer is "not covered".
- **T (trigger)**, about 10: prompts that must load the skill, plus
  negatives (the excluded topics, another genus, the neighbouring taxon
  skill). Number them after the last T in use (vervet T13–T22).
- **B (boundary)**: against each neighbour; add every one to
  `evals/BOUNDARIES.md`. A boundary test lives in the file of the first
  skill it should load.

Run:

```
scripts/validate.py --strict NAME
scripts/run-boundary-evals.py T13 T14 …  B49 B50 …   # new triggers and boundaries
scripts/run-boundary-evals.py --pair trigger           # all triggers, old skills too
scripts/run-knowledge-evals.py NAME --jobs 4
```

Read the with-skill answers in the results JSON yourself, because the
grader gets things wrong (baboon: 14/18 by the grader, about 16/18 on
reading). Runs count toward the usage limit. "result error: success"
means a session was stopped (usually the limit), not that the test
failed: rerun those IDs later. After any description change, rerun the
routing tests that touch it, with `--repeat 3` for borderline ones.

### 10. Package and hand over

`scripts/package.sh --strict NAME` → `dist/NAME.zip`. Check the ZIP has
no private files (`unzip -l`), commit, update the Status section of
`CLAUDE.md`, and give Kasper the steps: `walls push main`, then upload on
claude.ai (Plugins → Add → Upload plugin).

### Later: adding papers

When new PDFs arrive: copy each to `private/<slug>.pdf`, then
`fetch_texts.py` → summarise → check → add the paper's sites (step 6) →
`build_papers_md.py`, `render_overview.py`. Update the overview's Gaps
section, the paper count in SKILL.md and the "Missing papers" trap, and
`needed-pdfs.md`.

## Files a new skill ends up with

```
curation/NAME/
  collect.py make_registry.py oa_lookup.py fetch_texts.py fetch_supp.py
  supp_to_text.py xml_tables.py geocode_areas.py build_localities.py
  add_site_lines.py render_overview.py build_papers_md.py
  candidates.tsv screen.tsv selection.tsv papers.tsv oa_copies.tsv
  needed-pdfs.md check-YYYY-MM-DD.md overview.src.md
  sites/{raw_mentions,named_mentions,areas,areas_geocoded,corrections,area_coords_manual}.tsv
  sites/qc_report.md sites/wikidata_cache.json
  private/                      git-ignored: texts, PDFs, supplements, agent reports
skills/NAME/
  SKILL.md
  references/{overview,papers,glossary,localities}.md
  references/{localities,locality-mentions}.tsv
  references/conventions.md     symlink to shared/conventions.md
  scripts/geo.py
  summaries/TEMPLATE.md summaries/<slug>.md …
evals/NAME/questions.md         + rows in evals/BOUNDARIES.md
```

## Script differences: config or logic

Comparison of `curation/baboon-expert/` and `curation/vervet-expert/`
(2026-12-20). "Config" means the scripts differ only in values a
per-skill config file could hold. "Logic" means the code differs.

| Script | Difference | Kind |
|---|---|---|
| `fetch_supp.py`, `supp_to_text.py` | identical | — |
| `add_site_lines.py`, `render_overview.py` | skill name in path and docstring | config: NAME |
| `geocode_areas.py` | `COUNTRY_QID` has more countries in vervet | config: one shared country table (name → ISO2, Wikidata QID) covering both |
| `build_localities.py` | skill name; country → ISO2 table; vervet's `corrections.tsv` can key by `name@lat` or name as well as code | config + **logic** (vervet's version is a superset: take it) |
| `fetch_texts.py` | baboon: open copies hard-coded in `OA_COPIES`; vervet reads `oa_copies.tsv` | **logic** (take vervet's; move baboon's 9 copies to a TSV) |
| `collect.py` | queries `P`, `TOPIC`, `QUERIES`, `AUTHORS`; vervet's author queries use `NOT` exclusions instead of `TOPIC` | config (queries) + small **logic** (optional exclusion clause) |
| `make_registry.py` | baboon: parses `candidates.md` with a hand-typed DOI → slug table and uses the NCBI ID converter; vervet: reads `selection.tsv`, gets metadata from esummary, builds Author-Year labels, has `FIX` for odd names | **logic** (vervet's is the general one; baboon's was a first version) |
| baboon only: `build_list.py`, `build_sites.py`, `show.py` | candidate markdown from a hard-coded PMID table; regex extraction of sites from texts; reading aid | `build_list.py` superseded by `selection.tsv`; `show.py` is general; `build_sites.py` is one parser per paper's table, so only its helpers (`add`, precision classes, minus-sign fixes) are worth sharing |
| vervet only: `oa_lookup.py`, `xml_tables.py`, `build_papers_md.py` | OpenAlex lookup; JATS tables; papers.md generator | general, except `build_papers_md.py`'s `ROWS` (theme, taxa, data, content per slug) and theme names, which are per-skill data |
| `skills/*/scripts/geo.py` | genus name and example places in docstring and help (10 diff lines) | config |
| `summaries/TEMPLATE.md` | genus, species scheme, curation path | config |

So almost everything is config. The only logic differences are in
`build_localities.py`, `fetch_texts.py` and `make_registry.py`, and in
each case the vervet version does everything the baboon one does and more.
A shared version would be:

- `curation/lib/`: the vervet versions of the scripts, plus `show.py` and
  the helpers from `build_sites.py` from baboon. Each takes `--skill NAME` and reads
  `curation/NAME/config.toml`.
- That config holds: genus and common names, the PubMed queries,
  authors and exclusions, the species scheme for the template, and the
  theme names for papers.md.
- One shared country table.
- Per-skill data (`selection.tsv`, `oa_copies.tsv`, `sites/*.tsv`,
  `overview.src.md`, the theme rows for papers.md) stays in
  `curation/NAME/`.

Test: rerun the vervet and baboon builds with the shared scripts and check
that `references/` and the summaries' Sites lines come out unchanged
(`git diff` empty).
