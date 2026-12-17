---
name: admixture-introgression
description: |-
  Detecting and quantifying admixture and introgression: f-statistics (f2, f3, f4, D/ABBA-BABA), qpAdm and qpGraph (ADMIXTOOLS 2), local ancestry inference including the user's own tree-sequence-based LAI method, archaic and ghost segment calling (e.g. S*, Sprime, HMM callers, IBDmix), and telling introgression from ILS in data. Use for any question whose answer is about ancestry: who mixed with whom, when, in what proportions, and which segments came from where, also when tree sequences are the input, and how to run these methods on X-chromosome data.
  Not for questions about the genealogies themselves or how to infer or date them (use arg-inference).
  Not for interpreting X vs autosome ancestry, sex-biased introgression, X-linked sweeps or drive (use sex-chromosome-evolution).
  Not for size history with PSMC, MSMC2, SMC++ or dadi (use demographic-inference).
  Not for simulating admixture scenarios (use simulation).
---

# Admixture and introgression

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: the user's own LAI method and current ADMIXTOOLS 2
behaviour and pitfalls are what a general model lacks;
skip textbook definitions of f-statistics.

## Planned sections

- TODO **f-statistics.** Notation (the user's sign and ordering
  conventions), ADMIXTOOLS 2 vs classic ADMIXTOOLS, block jackknife,
  common misreadings.
- TODO **qpAdm and qpGraph.** Choosing right/outgroup populations, rotating
  designs, model rejection vs acceptance, known pitfalls.
- TODO **Local ancestry inference.** Existing tools and when they fail;
  the user's tree-sequence LAI method (inputs, assumptions, outputs,
  benchmarks).
- TODO **Archaic segment calling.** Reference-free vs reference-based
  callers, thresholds, false-positive control.
- TODO **ILS vs introgression.** Tests and their assumptions.
- TODO **Running methods on X-chromosome data.** Hemizygosity, phasing
  of male X, f-statistics and LAI on X. Interpreting X vs autosome
  differences (sex bias vs selection) belongs to sex-chromosome-evolution.

## Planned reference files

- TODO references/lai-method.md: the user's tree-sequence LAI method.
