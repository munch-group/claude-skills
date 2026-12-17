# Evals: meiosis-spermatogenesis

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
- Should load: meiosis-spermatogenesis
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

## B35: How does PRDM9 determine where meiotic double-strand breaks…
- Kind: boundary
- Pair: demographic-inference <-> meiosis-spermatogenesis
- Prompt: How does PRDM9 determine where meiotic double-strand breaks form?
- Should load: meiosis-spermatogenesis (Match: all)
- May also load: none
- Should not load: demographic-inference
- Why: Cell biology of recombination.

## B36: Why don't recombination hotspots disappear, given that they…
- Kind: boundary
- Pair: demographic-inference <-> meiosis-spermatogenesis
- Prompt: Why don't recombination hotspots disappear, given that they erode themselves, and what does PRDM9 have to do with it?
- Should load: meiosis-spermatogenesis (Match: all)
- May also load: coalescent-theory, demographic-inference
- Should not load: none
- Why: UNRESOLVED: hotspot evolution. The conventions table gives PRDM9 to meiosis-spermatogenesis; revisit when writing content.

## B37: Which genes escape MSCI in mouse pachytene spermatocytes
- Kind: boundary
- Pair: meiosis-spermatogenesis <-> sperm-chromatin
- Prompt: Which genes escape MSCI in mouse pachytene spermatocytes?
- Should load: meiosis-spermatogenesis (Match: all)
- May also load: none
- Should not load: sperm-chromatin
- Why: Sex-chromosome silencing during meiosis.

## B40: How is the X chromosome packaged in sperm…
- Kind: boundary
- Pair: meiosis-spermatogenesis <-> sperm-chromatin
- Prompt: How is the X chromosome packaged in sperm? Does postmeiotic sex chromatin stay distinct after protamination?
- Should load: meiosis-spermatogenesis, sperm-chromatin (Match: all)
- May also load: none
- Should not load: none
- Why: Silencing meets packaging in elongating spermatids.

## B42: In which spermatogenic cell types are the human…
- Kind: boundary
- Pair: sex-chromosome-evolution <-> meiosis-spermatogenesis
- Prompt: In which spermatogenic cell types are the human X-ampliconic genes expressed?
- Should load: meiosis-spermatogenesis (Match: all)
- May also load: sex-chromosome-evolution
- Should not load: none
- Why: Expression in the germline.

## B47: What does MSCI do
- Kind: boundary
- Pair: baboon-expert <-> meiosis-spermatogenesis
- Prompt: What does MSCI do?
- Should load: meiosis-spermatogenesis (Match: all)
- May also load: none
- Should not load: baboon-expert
- Why: General germline biology, no taxon.
