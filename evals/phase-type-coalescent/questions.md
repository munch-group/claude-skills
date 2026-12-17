# Evals: phase-type-coalescent

> Status: boundary questions written; knowledge and trigger questions are TODO.

Each question has a known answer so the skill can be checked with and
without it loaded. Three kinds:

- **knowledge**: the answer depends on content in the skill (notation,
  tool versions, benchmark numbers, the user's own methods).
- **trigger**: a prompt that should load this skill.
- **boundary**: a prompt near a neighbouring skill. The known answer is the
  routing: which skills load. Boundary questions live in the file of the
  first skill they should load; all of them are indexed in
  `evals/BOUNDARIES.md`.

Format for knowledge and trigger questions:

```
## Q1: short title
- Kind: knowledge | trigger
- Prompt: the question as the user would ask it
- Expected answer: the key facts a correct answer must contain
- Should load: phase-type-coalescent
- Source: paper DOI, doc URL or "user"
```

Format for boundary questions:

```
## B01: short title
- Kind: boundary
- Pair: skill-a <-> skill-b
- Prompt: the question as the user would ask it
- Should load: skills that must load (Match: all) or of which one must (Match: any)
- May also load: skills whose loading is acceptable but not required
- Should not load: skills whose loading is a failure
- Why: the rule from the descriptions that decides it
```

## Knowledge and trigger questions

- TODO

## Boundary questions

## B02: Build the subintensity matrix for the two-locus SMC'…
- Kind: boundary
- Pair: coalescent-theory <-> phase-type-coalescent
- Prompt: Build the subintensity matrix for the two-locus SMC' state space in Phasic and use it to compute the probability that the local tree changes between adjacent loci.
- Should load: phase-type-coalescent (Match: all)
- May also load: none
- Should not load: coalescent-theory
- Why: Matrix construction and Phasic code.

## B17: Compute the expected site frequency spectrum under a…
- Kind: boundary
- Pair: phase-type-coalescent <-> demographic-inference
- Prompt: Compute the expected site frequency spectrum under a bottleneck model using a time-inhomogeneous phase-type formulation.
- Should load: phase-type-coalescent (Match: all)
- May also load: none
- Should not load: demographic-inference
- Why: Phase-type computation of the SFS.

## B19: Could I replace dadi's diffusion-based expected SFS with…
- Kind: boundary
- Pair: phase-type-coalescent <-> demographic-inference
- Prompt: Could I replace dadi's diffusion-based expected SFS with one computed in Phasic to fit my demographic model?
- Should load: phase-type-coalescent, demographic-inference (Match: all)
- May also load: none
- Should not load: none
- Why: Combines both skills.
