---
name: baboon-expert
description: |-
  Literature knowledge base on wild baboons (genus Papio), starting with genomics: the six commonly recognised species (hamadryas, anubis/olive, yellow, chacma, Guinea, Kinda) and their populations and study sites (e.g. Amboseli), hybrid zones and documented admixture history, phylogeny and divergence times, reference genomes and population-genomic datasets, and structured summaries of individual papers (species, population, data, methods, main findings, DOI). Use when the user asks what is known about baboons, which study or dataset to cite, what a specific baboon paper found, or how baboon taxon and population names map onto each other.
  Not for how to run or interpret a method in general, even on baboon data (use the method skill: admixture-introgression, demographic-inference, arg-inference or simulation).
  Not for general sex-chromosome or germline biology (use sex-chromosome-evolution, meiosis-spermatogenesis or sperm-chromatin).
---

# Baboon expert

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: this is a curated literature base. State what a paper found
from its summary, cite it with its DOI, and say when no summary covers a
question rather than filling in from memory.

## Planned sections

- TODO **Overview.** Genus-level picture: species, distribution, phylogeny,
  hybrid zones, major genomic studies.
- TODO **How to use the summaries.** Find the paper summary in summaries/,
  cite by DOI, never paraphrase beyond what the summary says.
- TODO **Glossary.** Species, subspecies, populations, study sites and
  synonyms (references/glossary.md).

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
first-author-year-keyword.md, following `summaries/TEMPLATE.md`. Only the
user's own structured summaries go here, never full texts.

## Planned reference files

- TODO references/overview.md: genus overview.
- TODO references/glossary.md: species and population glossary.
- references/localities.md, localities.tsv, locality-mentions.tsv:
  gazetteer of study localities (done; see above).
