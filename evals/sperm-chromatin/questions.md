# Evals: sperm-chromatin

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
- Should load: sperm-chromatin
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

## B38: What fraction of histones is retained in human…
- Kind: boundary
- Pair: meiosis-spermatogenesis <-> sperm-chromatin
- Prompt: What fraction of histones is retained in human sperm, and where in the genome are they?
- Should load: sperm-chromatin (Match: all)
- May also load: none
- Should not load: meiosis-spermatogenesis
- Why: Sperm packaging.

## B39: At which step of spermiogenesis do transition proteins…
- Kind: boundary
- Pair: meiosis-spermatogenesis <-> sperm-chromatin
- Prompt: At which step of spermiogenesis do transition proteins appear, and what do they replace?
- Should load: sperm-chromatin (Match: all)
- May also load: meiosis-spermatogenesis
- Should not load: none
- Why: Histone-to-protamine transition; the staging may pull in meiosis-spermatogenesis.

## B44: Why do protamine genes evolve so fast
- Kind: boundary
- Pair: sex-chromosome-evolution <-> sperm-chromatin
- Prompt: Why do protamine genes evolve so fast?
- Should load: sperm-chromatin (Match: all)
- May also load: none
- Should not load: sex-chromosome-evolution
- Why: Protamine evolution belongs to sperm-chromatin.

## B48: How do I call TADs from my Hi-C…
- Kind: boundary
- Pair: sperm-chromatin (negative)
- Prompt: How do I call TADs from my Hi-C data on liver cells?
- Should load: none (Match: all)
- May also load: none
- Should not load: sperm-chromatin
- Why: Somatic chromatin: no skill should load.
