# Evals: coalescent-theory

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
- Should load: coalescent-theory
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

## B01: Derive the SMC' transition density for two loci…
- Kind: boundary
- Pair: coalescent-theory <-> phase-type-coalescent
- Prompt: Derive the SMC' transition density for two loci by hand, conditioning on the coalescence time at the left locus, and show where it differs from the SMC.
- Should load: coalescent-theory (Match: all)
- May also load: none
- Should not load: phase-type-coalescent
- Why: Analytic derivation, no matrix formulation.

## B03: What is the SMC' transition probability between discretised…
- Kind: boundary
- Pair: coalescent-theory <-> phase-type-coalescent
- Prompt: What is the SMC' transition probability between discretised time intervals i and j?
- Should load: coalescent-theory, phase-type-coalescent (Match: any)
- May also load: none
- Should not load: none
- Why: Deliberately ambiguous: says neither 'derive' nor 'matrix'. Known weak spot; fails only if neither loads.

## B14: Derive the expected TMRCA of n samples under…
- Kind: boundary
- Pair: simulation <-> coalescent-theory
- Prompt: Derive the expected TMRCA of n samples under the Kingman coalescent.
- Should load: coalescent-theory (Match: all)
- May also load: none
- Should not load: simulation
- Why: Pure derivation.

## B20: Derive Kimura's fixation probability for a new mutation…
- Kind: boundary
- Pair: coalescent-theory <-> sex-chromosome-evolution
- Prompt: Derive Kimura's fixation probability for a new mutation with selection coefficient s and dominance h in a diploid population.
- Should load: coalescent-theory (Match: all)
- May also load: none
- Should not load: sex-chromosome-evolution
- Why: General fixation probability, no sex-chromosome angle.

## B26: What is the probability of gene-tree discordance for…
- Kind: boundary
- Pair: coalescent-theory <-> admixture-introgression
- Prompt: What is the probability of gene-tree discordance for three species, given an internal branch of length T in coalescent units?
- Should load: coalescent-theory (Match: all)
- May also load: none
- Should not load: admixture-introgression
- Why: ILS theory.

## B28: Derive the expected number of recombination events in…
- Kind: boundary
- Pair: coalescent-theory <-> arg-inference
- Prompt: Derive the expected number of recombination events in the ARG of n samples over a region with scaled recombination rate rho.
- Should load: coalescent-theory (Match: all)
- May also load: none
- Should not load: arg-inference
- Why: ARG as a mathematical object.

## B30: Which events of a full ARG are lost…
- Kind: boundary
- Pair: coalescent-theory <-> arg-inference
- Prompt: Which events of a full ARG are lost when it is stored as a tskit tree sequence without unary nodes?
- Should load: coalescent-theory, arg-inference (Match: all)
- May also load: none
- Should not load: none
- Why: ARG definitions meet the tskit data model.
