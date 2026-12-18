# Wu et al. 2020: baboon germline mutation rate and male mutation bias from pedigrees

- **Citation:** [Wu et al., 2020](https://doi.org/10.1371/journal.pbio.3000838). A comparison of humans and baboons suggests germline mutation rates do not track cell divisions. *PLoS Biology* 18: e3000838.
- **DOI:** 10.1371/journal.pbio.3000838
- **Species:** P. anubis (captive), compared with humans.
- **Population / site:** SNPRC colony, San Antonio (founded in the 1960s from southern Kenya). 29 olive baboons in two 3–4-generation pedigrees: 12 focal F1 trios, with F2 offspring to verify transmission. Human comparison: 26 individuals in three 3-generation families (10 focal trios).
- **Sites:** `US-snprc`
- **Data:** WGS at mean ~45× (baboons) and ~24× (humans). Analyses restricted to ~1.6 Gb of human–baboon orthologous, well-covered sequence.
- **Methods:**
  - Identical DNM-calling pipelines in both species.
  - Clustered-DNM removal.
  - False-negative rate from simulated DNMs; false-discovery rate from F1→F2 transmission (Sanger validation was done in one human trio only).
  - Parent-of-origin by read-back and pedigree phasing.
  - Poisson regression on parental age.
  - Likelihood-ratio tests against a replication-driven (cell-division) model.
  - Comparison with low-frequency baboon SNP spectra.
- **Main findings:**
  1. Baboon de novo mutation rate:
     - **0.57 × 10⁻⁸ per bp per generation** (95% CI 0.51–0.64), assuming wild parental ages of 10.7 (male) and 10.2 (female) years. About 46% of the human rate estimated in parallel (1.23 × 10⁻⁸).
     - Across all callable regions: 0.62 × 10⁻⁸ (baboon) vs 1.33 × 10⁻⁸ (human).
     - In line with other Old World monkeys (rhesus 0.58 × 10⁻⁸).
  2. Male bias is the same as in humans: 82% of baboon DNMs are paternal (α ≈ 4.5) vs 80% in humans (α ≈ 4.0).
     - A replication model predicted ~2.2-fold higher α in humans; rejected (P = 3.8 × 10⁻⁸).
     - α is similar across mammals with very different generation times.
  3. Age effects:
     - Baboon paternal age effect 0.15 DNMs/yr (n.s.), not the predicted 1.5× stronger effect than humans (baboon SSCs ~33 vs ~23 divisions/yr). Rejected, P = 2.8 × 10⁻³.
     - Maternal age effect 0.55 DNMs/yr (P = 0.043, sensitive to one outlier).
     - The female rate difference between species fits mean age at reproduction.
     - Conclusion: germline mutations appear to track age more than cell divisions; the authors favour accumulating damage as the explanation, while noting it too requires assumptions.
  4. The mutation spectrum matches low-frequency baboon SNPs.
  5. Divergence puzzle: substitution rate ÷ yearly mutation rate implies an OWM–ape divergence ~65 My (baboon rates) or 64 My (human rates), vs ≤35 My from fossils. Reconciling these requires a slowdown of the yearly rate in **both** lineages, or the fossil-based split time is wrong. Yearly rates: baboon 5.49 × 10⁻¹⁰, 35% (95% CI 18–51%) higher than human 4.08 × 10⁻¹⁰, matching the 35% longer baboon substitution branch.
- **Caveats / notes:**
  - Only 12 baboon trios with a narrow paternal age range. Wild generation times are assumed from Amboseli (J. Tung, personal communication).
  - Minor inconsistency: the text says α is similar "in all 7 species", while the Fig. 3B legend refers to 9 mammalian species.
  - **This rate is widely used to scale baboon demographic inference** (e.g. coalescent-based dating in later papers). Check which μ and generation time a given study uses: rogers-2019-genomes predates this estimate.
  - Cross-skill: general mutation-rate and molecular-clock theory belongs to the demographic-inference and coalescent skills.
- **Topics:** mutation rate, de novo mutations, germline, male mutation bias, paternal age effect, maternal age effect, generation time, molecular clock, olive baboon, SNPRC colony, pedigree sequencing, mutation spectrum
- **Source read:** full text (published version; OA)
- **Summary written:** 2026-12-17
