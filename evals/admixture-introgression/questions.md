# Evals: admixture-introgression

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
- Should load: admixture-introgression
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

## B05: Using the tree sequence I inferred with Relate…
- Kind: boundary
- Pair: arg-inference <-> admixture-introgression
- Prompt: Using the tree sequence I inferred with Relate, assign local ancestry along each haplotype to one of two source populations.
- Should load: admixture-introgression (Match: all)
- May also load: none
- Should not load: arg-inference
- Why: Ancestry question with a tree sequence as input.

## B23: How should I compute f4-statistics on the X…
- Kind: boundary
- Pair: admixture-introgression <-> sex-chromosome-evolution
- Prompt: How should I compute f4-statistics on the X chromosome when males are hemizygous?
- Should load: admixture-introgression (Match: all)
- May also load: none
- Should not load: sex-chromosome-evolution
- Why: Running a method on X data.

## B25: Run local ancestry inference on the X and…
- Kind: boundary
- Pair: admixture-introgression <-> sex-chromosome-evolution
- Prompt: Run local ancestry inference on the X and the autosomes separately and tell me what the X/A ancestry ratio says about male vs female contributions.
- Should load: admixture-introgression, sex-chromosome-evolution (Match: all)
- May also load: none
- Should not load: none
- Why: Running the method and interpreting the result.

## B27: My D-statistic is significantly non-zero. Could ILS alone…
- Kind: boundary
- Pair: coalescent-theory <-> admixture-introgression
- Prompt: My D-statistic is significantly non-zero. Could ILS alone produce that?
- Should load: admixture-introgression (Match: all)
- May also load: coalescent-theory
- Should not load: none
- Why: Telling introgression from ILS in data.

## B32: How do I choose right (outgroup) populations for…
- Kind: boundary
- Pair: admixture-introgression <-> baboon-expert
- Prompt: How do I choose right (outgroup) populations for qpAdm on baboon data?
- Should load: admixture-introgression (Match: all)
- May also load: baboon-expert
- Should not load: none
- Why: Method question on baboon data; baboon-expert may load for the phylogeny.

## B51: How to run D statistics on vervet data
- Kind: boundary
- Pair: admixture-introgression <-> vervet-expert
- Prompt: How do I compute D statistics with ADMIXTOOLS on my vervet genomes, and how do I choose the outgroup?
- Should load: admixture-introgression (Match: all)
- May also load: vervet-expert
- Should not load: none
- Why: Method question on vervet data: method skill; vervet-expert may add context.
