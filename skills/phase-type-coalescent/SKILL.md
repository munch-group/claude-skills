---
name: phase-type-coalescent
description: |-
  Phase-type distributions applied to coalescent models, in the user's notation and following the conventions of the user's own Phasic library: building state spaces and subintensity matrices for the standard, structured and two-locus (SMC') coalescent, reward vectors and reward transformation, moments, covariances and Laplace transforms, discrete phase-type distributions and the site frequency spectrum, time-inhomogeneous models, and SVGD (Stein variational gradient descent) inference built on these. Use when the user writes or debugs Phasic code, asks for a subintensity matrix, or wants SMC' or other transition probabilities constructed or computed with matrix methods.
  Not for analytic coalescent derivations with no matrix formulation (use coalescent-theory).
  Not for SFS-based demographic inference with moments or dadi (use demographic-inference).
  Not for msprime or SLiM simulations used to check results (use simulation).
---

# Phase-type coalescent

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: focus on the user's notation and Phasic's API and conventions,
which a general model cannot know, and on numerical pitfalls; skip the
textbook definition of phase-type distributions.

## Planned sections

- TODO **Notation.** Symbols for the initial distribution, subintensity
  matrix, exit vector, Green's matrix and rewards; how they map onto
  Bladt and Nielsen and onto Hobolth et al.
- TODO **Phasic conventions.** Current version, how graphs/state spaces are
  built, naming, indexing (0- vs 1-based), and which functions return what.
- TODO **State-space construction.** Recipes for the standard, structured
  and two-locus coalescent; state-space size and how to keep it tractable.
- TODO **Moments and transforms.** Reward transformation, higher moments,
  covariances between rewards, Laplace transforms.
- TODO **SMC' via phase-type.** Building the two-locus transition matrix;
  boundary with coalescent-theory (analytic derivation lives there).
- TODO **Discrete phase-type and the SFS.**
- TODO **Time-inhomogeneous models.** Piecewise-constant epochs.
- TODO **SVGD inference.** Setup, kernels, step sizes, diagnostics and known
  failure modes.
- TODO **Numerical pitfalls.** Matrix exponentials, ill-conditioning, large
  state spaces.

## Planned reference files

- TODO references/phasic-api.md: Phasic API notes, loaded when writing code.
- TODO references/svgd.md: SVGD setup and diagnostics.
