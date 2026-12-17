# Evals: baboon-expert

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
- Should load: baboon-expert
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

## B31: What have genomic studies found about anubis ancestry…
- Kind: boundary
- Pair: admixture-introgression <-> baboon-expert
- Prompt: What have genomic studies found about anubis ancestry in Amboseli yellow baboons?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: admixture-introgression
- Why: What is known about baboons.

## B33: Is the anubis ancestry in Amboseli baboons sex-biased
- Kind: boundary
- Pair: admixture-introgression <-> baboon-expert
- Prompt: Is the anubis ancestry in Amboseli baboons sex-biased?
- Should load: baboon-expert (Match: all)
- May also load: sex-chromosome-evolution, admixture-introgression
- Should not load: none
- Why: Asks what is known; the X/A interpretation skill may also load.

## B46: What is known about X-linked selective sweeps in…
- Kind: boundary
- Pair: baboon-expert <-> sex-chromosome-evolution
- Prompt: What is known about X-linked selective sweeps in baboons?
- Should load: baboon-expert (Match: all)
- May also load: sex-chromosome-evolution
- Should not load: none
- Why: Baboon-specific findings; general X-sweep biology may also load.
