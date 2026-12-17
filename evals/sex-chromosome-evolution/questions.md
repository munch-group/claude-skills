# Evals: sex-chromosome-evolution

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
- Should load: sex-chromosome-evolution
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

## B21: How does the fixation probability of a recessive…
- Kind: boundary
- Pair: coalescent-theory <-> sex-chromosome-evolution
- Prompt: How does the fixation probability of a recessive beneficial X-linked mutation compare with that of an autosomal one?
- Should load: sex-chromosome-evolution (Match: all)
- May also load: coalescent-theory
- Should not load: none
- Why: X-specific population genetics; theory may also load.

## B22: Will an X-linked driver that kills Y-bearing sperm…
- Kind: boundary
- Pair: coalescent-theory <-> sex-chromosome-evolution
- Prompt: Will an X-linked driver that kills Y-bearing sperm go to fixation, and how does an unlinked suppressor change that?
- Should load: sex-chromosome-evolution (Match: all)
- May also load: none
- Should not load: coalescent-theory
- Why: Drive dynamics.

## B24: Introgressed ancestry is lower on the X than…
- Kind: boundary
- Pair: admixture-introgression <-> sex-chromosome-evolution
- Prompt: Introgressed ancestry is lower on the X than on the autosomes in my data. Is that evidence of sex-biased admixture, or could selection on the X explain it?
- Should load: sex-chromosome-evolution (Match: all)
- May also load: none
- Should not load: admixture-introgression
- Why: Interpreting X vs autosome ancestry. This was the pair most likely to misfire.

## B41: Why have X-ampliconic gene families expanded in mammals
- Kind: boundary
- Pair: sex-chromosome-evolution <-> meiosis-spermatogenesis
- Prompt: Why have X-ampliconic gene families expanded in mammals?
- Should load: sex-chromosome-evolution (Match: all)
- May also load: none
- Should not load: meiosis-spermatogenesis
- Why: Evolutionary question.

## B43: Could X-ampliconic genes escaping postmeiotic silencing be a…
- Kind: boundary
- Pair: sex-chromosome-evolution <-> meiosis-spermatogenesis
- Prompt: Could X-ampliconic genes escaping postmeiotic silencing be a sign of X/Y conflict?
- Should load: sex-chromosome-evolution, meiosis-spermatogenesis (Match: all)
- May also load: none
- Should not load: none
- Why: Asks both why (conflict) and how (silencing).

## B45: Could X/Y meiotic drive act through sperm chromatin…
- Kind: boundary
- Pair: sex-chromosome-evolution <-> sperm-chromatin
- Prompt: Could X/Y meiotic drive act through sperm chromatin packaging, and is there evidence for that in mice?
- Should load: sex-chromosome-evolution, sperm-chromatin (Match: all)
- May also load: none
- Should not load: none
- Why: Drive mechanism through packaging.
