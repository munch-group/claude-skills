---
name: vervet-expert
description: |-
  Literature knowledge base on vervets and African green monkeys (genus Chlorocebus), starting with genomics: the six species (green monkey, tantalus, grivet, Bale monkey, vervet, malbrouck) and their populations and study sites, mtDNA clades and Y-chromosome discordance, ancient gene flow and hybridisation, phylogeny and divergence times, the Caribbean, Cabo Verde and island populations, the Vervet Research Colony and ChlSab1.1 genome, SIV and selection, body size and life history, and structured paper summaries (species, population, data, methods, findings, DOI). Use when the user asks what is known about vervets or African green monkeys, which study or dataset to cite, what a specific Chlorocebus paper found, or how Chlorocebus taxon and clade names map.
  Not for baboons (use baboon-expert) or for how to run or interpret a method in general, even on vervet data (use admixture-introgression, demographic-inference, arg-inference or simulation).
  Not for Vero cells or SIV/biomedical immunology.
---

# Vervet expert

A curated literature base on vervets and African green monkeys
(*Chlorocebus*): 20 structured paper summaries, a genus overview, a
glossary of names and clade labels, and a gazetteer of study localities.
More papers are on the list but not yet summarised; they are named in
[references/papers.md](references/papers.md).

Shared notation for all skills: [references/conventions.md](references/conventions.md).

## Ground rules

- **Answer from the summaries.** State what a paper found only from its
  summary in `summaries/`, and open the summary first; the overview and
  index are for finding papers, not for quoting numbers.
- **Say when nothing covers it.** If no summary covers the question, say
  so plainly, and name a listed-but-unsummarised paper if one fits.
  General knowledge may be added only if clearly marked as not coming
  from the curated papers.
- **Cite** in Author-Year form with up to two author names and "et al."
  otherwise, linked to the DOI exactly as in the summary's Citation line.
  Link only papers whose summary (or row in
  [references/papers.md](references/papers.md)) you have opened in this
  conversation, and copy the link from there: never write a DOI from
  memory or carry one over from another paper. If you have not opened
  it, give the Author-Year label without a link. Example:
  ([Svardal et al., 2017](https://doi.org/10.1038/ng.3980)).
  Where two papers share a label, add the letter used in
  [references/papers.md](references/papers.md) (Haus et al., 2013a/b;
  Turner et al., 2016a/b).
- **Pass on caveats.** Each summary has a Caveats line: low coverage,
  preprint source, internal inconsistencies in the paper. Mention the
  ones that bear on the answer, and when papers disagree, give both.

## Where to look

| Question | Start with |
|---|---|
| What is known about X (taxa, phylogeny, gene flow, Bale monkey, Caribbean, demography, body size) | [references/overview.md](references/overview.md), then the summaries it cites |
| Which paper or dataset covers X; what to cite | [references/papers.md](references/papers.md) (by theme, with data type) |
| What did paper X find | its summary in `summaries/` (file names in papers.md) |
| What does a species, subspecies, mtDNA clade (C1–C9), CF/FF or resource name mean | [references/glossary.md](references/glossary.md) |
| Where is a site, are two samples the same population, how far apart | `scripts/geo.py` and [references/localities.md](references/localities.md) (below) |

To search the summaries by keyword, grep their Topics, Species and
Population lines, e.g. `grep -il "samara" summaries/*.md` or
`grep -l "Topics:.*introgression" summaries/*.md`.

## Traps that often matter

- **Names.** "African green monkey", "vervet" and *Cercopithecus
  aethiops* can mean any *Chlorocebus*; genome papers may call all of
  them subspecies of *C. aethiops*. In colony papers "vervet" is
  Caribbean *C. sabaeus*. Map names with the glossary before comparing
  papers.
- **mtDNA is not species.** Clades C1–C9 follow geography; every species
  but *C. sabaeus* is in more than one clade. Do not infer a population's
  species or ancestry from mtDNA alone.
- **The tree is disputed.** Warren et al. and Svardal et al. put
  *C. sabaeus* first; Pfeifer (2017) puts *C. aethiops* first, and the
  papers dispute each other's diversity estimates. Give both.
- **Dates depend on assumptions.** Report the mutation rate and generation
  time a paper used (overview section 10); mtDNA dates (~2.8 Mya) and
  nuclear split times (~0.1–0.6 Mya) are not comparable.
- **Preprint.** The Pfeifer 2017 demography summary was written from the
  bioRxiv preprint; the published numbers may differ.
- **Missing papers.** The direct vervet mutation rate, the genetic maps,
  the Dryas monkey genome and the older St Kitts, morphology and
  cytogenetics papers are listed but not summarised; say so if a
  question depends on them.

## Localities, names and distances

Study sites appear under many names and codes (Samara, the Accra plains,
Bale CF/FF sites, South African region codes such as NW1 or SC3). Before
saying two papers sampled the same or different populations, or giving
any distance, resolve the names with `scripts/geo.py` and read
[references/localities.md](references/localities.md) (usage, precision
classes, known coordinate errors). Every summary has a `Sites:` line with
locality ids. Never estimate distances from memory.

## Paper summaries

One structured summary per paper in `summaries/`, named
first-author-year-keyword.md, following `summaries/TEMPLATE.md`: citation,
DOI, species, population and sites, data, methods, numbered main
findings, caveats, topics, and whether the full text was read. They are
the user's own structured summaries, never full texts.

Summaries cross-reference other papers by file name. A name with no file
in `summaries/` is a listed but unsummarised paper (papers.md, "Not yet
summarised"): say so rather than describe what it found.

## Files

- [references/overview.md](references/overview.md): genus overview with citations.
- [references/papers.md](references/papers.md): index of all summaries by theme, and the papers not yet summarised.
- [references/glossary.md](references/glossary.md): taxa, clade labels, terms, resources.
- [references/localities.md](references/localities.md), `references/localities.tsv`,
  `references/locality-mentions.tsv`: locality gazetteer.
- `scripts/geo.py`: locality lookups and distances (Python standard library).
- `summaries/`: one file per paper.
