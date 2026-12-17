---
name: admixture-introgression
description: |-
  Detecting and quantifying admixture and introgression: f-statistics (f2, f3, f4, D/ABBA-BABA), qpAdm and qpGraph (ADMIXTOOLS 2), local ancestry inference including the user's own tree-sequence-based LAI method, archaic and ghost segment calling (e.g. S*, Sprime, HMM callers, IBDmix), telling introgression from ILS in data, and sex-biased admixture or introgression inferred from X-chromosome vs autosome ancestry. Use for any question whose answer is about ancestry: who mixed with whom, when, in what proportions, and which segments came from where, also when tree sequences are the input.
  Not for questions about the genealogies themselves or how to infer or date them (use arg-inference).
  Not for X-linked sweeps, meiotic drive or X/Y conflict (use sex-chromosome-conflict).
  Not for size history with PSMC, MSMC2, SMC++ or dadi (use demographic-inference).
  Not for simulating admixture scenarios (use simulation).
---

# Admixture and introgression

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: the user's own LAI method, current ADMIXTOOLS 2 behaviour and
pitfalls, and the X-vs-autosome reasoning are what a general model lacks;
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
- TODO **Sex-biased introgression from X vs autosomes.** Expected X/A
  ancestry ratios under sex-biased admixture, confounders (selection on X,
  different Ne, recombination); boundary with sex-chromosome-conflict.

## Planned reference files

- TODO references/lai-method.md: the user's tree-sequence LAI method.
- TODO references/x-vs-autosomes.md: derivations and expectations for X/A
  ancestry.
