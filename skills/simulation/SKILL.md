---
name: simulation
description: |-
  Simulating genomic data with msprime, SLiM and stdpopsim: current APIs and changes between versions, msprime Demography objects and the demography debugger, recombination and mutation maps, selection and sweeps in SLiM, tree-sequence recording, recapitation and mutation overlay via pyslim, stdpopsim species, models, genetic maps and DFEs (and adding new ones), and performance and scaling. Use whenever the main task is writing, fixing, checking or speeding up a simulation, including simulations made to test methods covered by the other skills.
  Not for the theory a simulation is meant to check (use coalescent-theory or phase-type-coalescent).
  Not for running a specific inference method on simulated output (use that method's skill: arg-inference, demographic-inference or admixture-introgression).
  Not for the biology of meiotic drive or X-linked sweeps being modelled (use sex-chromosome-evolution).
---

# Simulation

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: API details change between versions and are where general
models write broken code; keep current versions, idioms and pitfalls here,
dated.

## Planned sections

- TODO **Versions.** Current msprime, SLiM, pyslim, tskit and stdpopsim
  versions and the API changes that matter (msprime 0.x vs 1.x, SLiM 4.x/5.x).
- TODO **msprime.** Demography, population splits and admixture, migration
  matrix direction, ploidy and time units, sim_ancestry vs sim_mutations.
- TODO **SLiM.** Scaling, sweeps, sex chromosomes and drive, tree-sequence
  recording, recapitation.
- TODO **stdpopsim.** Catalog use, adding a species or model, DFEs and
  genetic maps.
- TODO **Checking simulations.** Comparing against theory (expected
  coalescence times, SFS), demography debugger.
- TODO **Performance.** What scales badly and what to do about it.

## Planned reference files

- TODO references/msprime.md: msprime idioms and pitfalls.
- TODO references/slim.md: SLiM recipes the user relies on.
