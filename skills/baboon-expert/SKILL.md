---
name: baboon-expert
description: |-
  Literature knowledge base on wild baboons (genus Papio), starting with genomics: the six recognised species (hamadryas, anubis/olive, yellow, chacma, Guinea, Kinda) and their populations and study sites (e.g. Amboseli), hybrid zones and documented admixture history, phylogeny and divergence times, the kipunji and related papionins, baboon mutation and recombination rates and generation times, reference genomes and population-genomic datasets, and structured summaries of papers (species, population, data, methods, findings, DOI). Use when the user asks what is known about baboons, which study or dataset to cite, what a specific baboon paper found, or how baboon taxon and population names map onto each other.
  Not for how to run or interpret a method in general, even on baboon data (use the method skill: admixture-introgression, demographic-inference, arg-inference or simulation).
  Not for general sex-chromosome or germline biology (use sex-chromosome-evolution, meiosis-spermatogenesis or sperm-chromatin).
---

# Baboon expert

A curated literature base on wild and captive baboons (*Papio*): 87
structured paper summaries, a genus overview, a glossary of names and
clade labels, and a gazetteer of study localities.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

## Ground rules

- **Answer from the summaries.** State what a paper found only from its
  summary in `summaries/`, and open the summary first; the overview and
  index are for finding papers, not for quoting numbers.
- **Say when nothing covers it.** If no summary covers the question, say
  so plainly. General knowledge may be added only if clearly marked as
  not coming from the curated papers.
- **Cite** in Author-Year form with up to two author names and "et al."
  otherwise, linked to the DOI exactly as in the summary's Citation line.
  Link only papers whose summary (or row in
  [references/papers.md](references/papers.md)) you have opened in this
  conversation, and copy the link from there: never write a DOI from
  memory or carry one over from another paper. If you have not opened
  it, give the Author-Year label without a link. Example:
  ([Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153)).
  Where two papers share a label, add the letter used in
  [references/papers.md](references/papers.md) (e.g. Kopp et al., 2014a).
- **Pass on caveats.** Each summary has a Caveats line: small samples,
  later revisions, internal inconsistencies in the paper. Mention the
  ones that bear on the answer, and when papers disagree, give both.

## Where to look

| Question | Start with |
|---|---|
| What is known about X (origin, phylogeny, hybrid zones, social systems, Arabia, demography) | [references/overview.md](references/overview.md), then the summaries it cites |
| Which paper or dataset covers X; what to cite | [references/papers.md](references/papers.md) (by theme, with data type) |
| What did paper X find | its summary in `summaries/` (file names in papers.md) |
| What does a species, subspecies, mtDNA clade label, social term or assembly name mean; how do naming schemes map | [references/glossary.md](references/glossary.md) |
| Where is a site, are two samples the same population, how far apart | `scripts/geo.py` and [references/localities.md](references/localities.md) (below) |

To search the summaries by keyword, grep their Topics, Species and
Population lines, e.g. `grep -il "kafue" summaries/*.md` or
`grep -l "Topics:.*Y chromosome" summaries/*.md`.

## Traps that often matter

- **mtDNA is not species.** mtDNA clades follow geography; olive, yellow
  and chacma are para- or polyphyletic, mainly through nuclear swamping by
  immigrant males. Never infer a population's species or ancestry from
  mtDNA alone (overview section 4).
- **"Papio hamadryas"** in older and colony papers often means baboons in
  general, not hamadryas. Five-species papers have no Kinda.
- **Colony labels are unreliable.** SNPRC species and cross records are
  wrong for roughly a tenth of animals, and "yellow" founders are admixed.
- **Assemblies differ.** Panu_3.0 and Panubis1.0 number chromosomes
  differently, and an olive reference biases D statistics towards olive.
- **Dates and Ne depend on assumptions.** Report the mutation rate,
  generation time or calibration a paper used (overview section 10), and
  do not compare mtDNA and nuclear split times as if equivalent.
- **Missing papers.** Disotell 1994, Nagel 1973 and Phillips-Conroy et
  al. 1991 are not summarised; say so if a question depends on them.

## Localities, names and distances

Study sites appear under many names and codes (Chunga = Kafue NP HQ;
Kib1 in one paper is Kb2 in another; "Segera" is two places). Before
saying two papers sampled the same or different populations, or giving
any distance, resolve the names with `scripts/geo.py` and read
[references/localities.md](references/localities.md) (usage, precision
classes, known name traps and coordinate errors). Every summary has a
`Sites:` line with locality ids. Never estimate distances from memory.

## Paper summaries

One structured summary per paper in `summaries/`, named
first-author-year-keyword.md, following `summaries/TEMPLATE.md`: citation,
DOI, species, population and sites, data, methods, numbered main
findings, caveats, topics, and whether the full text was read. They are
the user's own structured summaries, never full texts.

## Files

- [references/overview.md](references/overview.md): genus overview with citations.
- [references/papers.md](references/papers.md): index of all summaries by theme.
- [references/glossary.md](references/glossary.md): taxa, clade labels, terms, resources.
- [references/localities.md](references/localities.md), `references/localities.tsv`,
  `references/locality-mentions.tsv`: locality gazetteer.
- `scripts/geo.py`: locality lookups and distances (Python standard library).
- `summaries/`: one file per paper.
