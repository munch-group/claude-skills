---
name: arg-inference
description: |-
  Inferring and using genealogies and ancestral recombination graphs (ARGs) from sequence data: Relate, tsinfer and tsdate, SINGER, ARGweaver, Threads and related tools, with current versions, input requirements (phasing, ancestral alleles, masks, genetic maps), pitfalls and failure modes; the tskit tree-sequence data model and API for analysing inferred ARGs; coalescence rates estimated from inferred ARGs; and published accuracy benchmarks (topology, node times, branch lengths). Use when the user asks which ARG method to use, how to run or debug one, how to read or post-process an inferred tree sequence, or how accurate inferred genealogies are.
  Not for ARG theory as mathematics (use coalescent-theory).
  Not for ancestry questions answered with tree sequences, including local ancestry and the user's tree-sequence LAI method (use admixture-introgression); questions about the genealogies themselves stay here.
  Not for simulating tree sequences with msprime or SLiM (use simulation).
---

# ARG inference

> Status: scaffold. Sections below are planned; content is TODO.

Shared notation for all skills: [references/conventions.md](references/conventions.md).

Scope rule: tool versions, flags, input requirements, known bugs and
benchmark numbers change fast and are what a general model gets wrong; keep
those here with dates and sources.

## Planned sections

- TODO **Choosing a method.** Decision table by sample size, phasing,
  data quality and question (topology, dates, sampling posterior).
- TODO **Per-tool notes.** Relate, tsinfer + tsdate, SINGER, ARGweaver,
  Threads: current version, inputs, key options, runtime, known pitfalls.
  Each entry dated.
- TODO **tskit.** Data model points that trip people up (nodes vs
  individuals, unary nodes, simplify, sample flags, time units) and API
  idioms for common analyses.
- TODO **Coalescence rates from inferred ARGs.** Relate's population-size
  estimation and alternatives; biases.
- TODO **Accuracy benchmarks.** Published comparisons, what was measured,
  and which conclusions are robust.
- TODO **Boundary with admixture-introgression.** Genealogy questions stay
  here; ancestry questions, including the user's LAI method, go there.

## Planned reference files

- TODO references/tools.md: per-tool details, loaded when running a tool.
- TODO references/benchmarks.md: benchmark results with citations.
