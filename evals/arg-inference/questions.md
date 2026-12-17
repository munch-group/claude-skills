# Evals: arg-inference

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
- Should load: arg-inference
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

## B04: I ran tsinfer and tsdate on my admixed…
- Kind: boundary
- Pair: arg-inference <-> admixture-introgression
- Prompt: I ran tsinfer and tsdate on my admixed samples and some node ages are far older than the population split. Is that a dating artefact, and how do I fix it?
- Should load: arg-inference (Match: all)
- May also load: none
- Should not load: admixture-introgression
- Why: Question about the genealogy itself (dating), even though the samples are admixed.

## B06: My tree-sequence LAI calls are noisy near recombination…
- Kind: boundary
- Pair: arg-inference <-> admixture-introgression
- Prompt: My tree-sequence LAI calls are noisy near recombination breakpoints. Is that because the inferred trees are wrong there, or is it a problem in the LAI method?
- Should load: arg-inference, admixture-introgression (Match: all)
- May also load: none
- Should not load: none
- Why: Asks about both the genealogy and the ancestry method.

## B07: How do I get coalescence-rate curves out of…
- Kind: boundary
- Pair: arg-inference <-> demographic-inference
- Prompt: How do I get coalescence-rate curves out of Relate, and how do I deal with noise in the most recent epochs?
- Should load: arg-inference (Match: all)
- May also load: none
- Should not load: demographic-inference
- Why: Coalescence rates from inferred ARGs belong to arg-inference.

## B09: My Relate population-size curve and my PSMC curve…
- Kind: boundary
- Pair: arg-inference <-> demographic-inference
- Prompt: My Relate population-size curve and my PSMC curve disagree before 100 kya. Which one should I trust?
- Should load: arg-inference, demographic-inference (Match: all)
- May also load: none
- Should not load: none
- Why: Compares a method from each skill.

## B11: Given a tree sequence simulated with msprime, compute…
- Kind: boundary
- Pair: arg-inference <-> simulation
- Prompt: Given a tree sequence simulated with msprime, compute the pairwise TMRCA between two samples along the genome with tskit.
- Should load: arg-inference, simulation (Match: any)
- May also load: none
- Should not load: none
- Why: UNASSIGNED: tskit analysis of simulated output has no owner yet. Decide and tighten this test.

## B12: Compare the trees tsinfer inferred with the true…
- Kind: boundary
- Pair: arg-inference <-> simulation
- Prompt: Compare the trees tsinfer inferred with the true msprime trees using the KC distance, to measure inference accuracy.
- Should load: arg-inference (Match: all)
- May also load: simulation
- Should not load: none
- Why: Accuracy benchmarking of ARG inference; simulation may also load for the msprime side.

## B29: Which ARG inference method gives the most accurate…
- Kind: boundary
- Pair: coalescent-theory <-> arg-inference
- Prompt: Which ARG inference method gives the most accurate node times for 500 diploid genomes?
- Should load: arg-inference (Match: all)
- May also load: none
- Should not load: coalescent-theory
- Why: Choosing an inference method; benchmarks.
