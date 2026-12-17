# Evals: simulation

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
- Should load: simulation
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

## B10: Write an msprime simulation of three populations with…
- Kind: boundary
- Pair: arg-inference <-> simulation
- Prompt: Write an msprime simulation of three populations with a pulse of admixture 500 generations ago and save the tree sequence.
- Should load: simulation (Match: all)
- May also load: none
- Should not load: arg-inference
- Why: Writing a simulation.

## B13: Check with msprime that the mean TMRCA of…
- Kind: boundary
- Pair: simulation <-> coalescent-theory
- Prompt: Check with msprime that the mean TMRCA of 10 samples matches the coalescent expectation, and tell me which time scaling msprime uses.
- Should load: simulation (Match: all)
- May also load: coalescent-theory
- Should not load: none
- Why: Main task is checking a simulation; theory may also load.

## B15: In SLiM, set up a selective sweep on…
- Kind: boundary
- Pair: simulation <-> sex-chromosome-evolution
- Prompt: In SLiM, set up a selective sweep on the X chromosome with hemizygous males.
- Should load: simulation (Match: all)
- May also load: sex-chromosome-evolution
- Should not load: none
- Why: Writing SLiM code; the X-linked biology may also load.

## B16: Simulate a 10% admixture pulse with msprime and…
- Kind: boundary
- Pair: simulation <-> admixture-introgression
- Prompt: Simulate a 10% admixture pulse with msprime and then run qpAdm on the output to check its power to detect it.
- Should load: simulation, admixture-introgression (Match: all)
- May also load: none
- Should not load: none
- Why: Writing a simulation and running an admixture method on it.
