# Evals: demographic-inference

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
- Should load: demographic-inference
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

## B08: Set up MSMC2 on four phased genomes per…
- Kind: boundary
- Pair: arg-inference <-> demographic-inference
- Prompt: Set up MSMC2 on four phased genomes per population and estimate cross-coalescence rates between them.
- Should load: demographic-inference (Match: all)
- May also load: none
- Should not load: arg-inference
- Why: MSMC2 analysis.

## B18: Fit a two-epoch model to my folded SFS…
- Kind: boundary
- Pair: phase-type-coalescent <-> demographic-inference
- Prompt: Fit a two-epoch model to my folded SFS with moments and get confidence intervals.
- Should load: demographic-inference (Match: all)
- May also load: none
- Should not load: phase-type-coalescent
- Why: moments analysis.

## B34: Estimate a fine-scale recombination map for my population…
- Kind: boundary
- Pair: demographic-inference <-> meiosis-spermatogenesis
- Prompt: Estimate a fine-scale recombination map for my population with pyrho.
- Should load: demographic-inference (Match: all)
- May also load: none
- Should not load: meiosis-spermatogenesis
- Why: Estimating a recombination map from data.
