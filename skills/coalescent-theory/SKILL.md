---
name: coalescent-theory
description: |-
  Coalescent and population-genetic theory in the user's notation: Wright-Fisher and Moran models and diffusion limits, the Kingman coalescent, variable population size, the structured coalescent, the coalescent with recombination and ARGs as mathematical objects, SMC and SMC' including analytic derivation of their transition densities, ILS under the multispecies coalescent, and fixation probabilities. Use to derive, check or explain a result, verify a manuscript formula, or choose notation. Theory, not software.
  Not for phase-type or subintensity-matrix formulations, including SMC' transition matrices built with matrix methods (use phase-type-coalescent).
  Not for inferring ARGs or using tskit (use arg-inference).
  Not for telling ILS from introgression in data (use admixture-introgression).
  Not for X-linked or drive-specific dynamics (use sex-chromosome-evolution).
  Not for the cell biology of meiotic recombination (use meiosis-spermatogenesis).
  Not for writing simulations (use simulation).
---

# Coalescent theory

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).
Read it before writing any formula.

Scope rule: this skill holds what a strong general model tends to get wrong
or does not know (the user's notation, time-scaling conventions, subtle
derivation steps), not textbook material it already handles well.

## Planned sections

- TODO **Notation and scaling.** The user's symbols and units (haploid vs
  diploid N, time in generations vs coalescent units, θ and ρ per site vs per
  locus) and where they differ from Wakeley, Hein et al. and Durrett.
- TODO **Common errors.** Factor-of-two mistakes between Moran and
  Wright-Fisher, between haploid and diploid scaling, and in rates per pair
  vs per lineage.
- TODO **SMC vs SMC'.** Which events each model allows, analytic derivation
  of the transition density, where SMC' is exact for two loci, and the
  boundary with phase-type-coalescent (matrix forms live there).
- TODO **Structured coalescent.** Forward vs backward migration rates and the
  user's convention for the migration matrix.
- TODO **ARGs.** Definitions in use (full ARG vs "ARG" in the tskit sense,
  diamonds, unary nodes) and how they map onto each other.
- TODO **ILS.** Multispecies coalescent probabilities of gene-tree
  discordance, with the user's notation for internal branch lengths.
- TODO **Fixation probabilities.** Kimura's formula and its variants, with the
  parameterisation the user uses (s, h, N vs Ne).

## Planned reference files

- TODO references/derivations.md: worked derivations, loaded only when a
  full derivation is needed.
