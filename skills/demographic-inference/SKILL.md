---
name: demographic-inference
description: |-
  Inferring population size history, split times and migration from genomic data with PSMC, MSMC2 (and MSMC-IM), SMC++, moments and dadi (SFS-based), and fastsimcoal2: current versions, input preparation (masks, phasing, SFS construction, polarisation), settings, scaling by mutation rate and generation time, known biases and artefacts, model choice, uncertainty and bootstrapping, and interpretation of results. Use when the user plans, runs, debugs, compares or interprets a demographic inference analysis.
  Not for the theory behind SMC-based likelihoods or derivation of SMC' transition densities (use coalescent-theory; matrix formulations: phase-type-coalescent).
  Not for coalescence rates estimated from inferred ARGs, e.g. Relate (use arg-inference).
  Not for f-statistics, qpAdm, admixture proportions or introgressed segments (use admixture-introgression).
  Not for simulating demographic models (use simulation).
---

# Demographic inference

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: current tool versions, input-preparation pitfalls, known
artefacts and how to scale and interpret output, which general models often
get wrong; not the textbook idea of each method.

## Planned sections

- TODO **Choosing a method.** By sample size, phasing, time depth and the
  question asked.
- TODO **PSMC.** Inputs, time-interval patterns, bootstrapping, scaling to
  years, known artefacts (false peaks from structure, recent-time noise).
- TODO **MSMC2 and MSMC-IM.** Phasing requirements, masks, cross-coalescence
  and interpretation of split times.
- TODO **SMC++.** Distinguished lineages, split models, pitfalls.
- TODO **moments and dadi.** SFS construction, projection, polarisation
  errors, optimisation, model comparison, uncertainty (GIM/bootstraps).
- TODO **fastsimcoal2.** Template/estimation files, likelihood maximisation
  runs, model choice, bootstrapping.
- TODO **Scaling and units.** Mutation rate and generation time choices and
  how they propagate.

## Planned reference files

- TODO references/tools.md: per-tool commands and settings.
