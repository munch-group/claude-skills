# Storz et al. 2002 (MBE): microsatellite evidence for a long-term decline of savannah baboons

- **Citation:** [Storz et al., 2002](https://doi.org/10.1093/oxfordjournals.molbev.a004022). Genetic evidence for long-term population decline in a savannah-dwelling primate: inferences from a hierarchical Bayesian model. *Molecular Biology and Evolution* 19: 1981–1990.
- **DOI:** 10.1093/oxfordjournals.molbev.a004022
- **Species:** P. cynocephalus (called "savannah baboon").
- **Population / site:** Blood samples from 100 baboons described as from "a contiguous portion of the species range in East Africa"; the cited sources (Altmann et al. 1996; storz-2002-ne) are the Amboseli study population, Kenya.
- **Sites:** `KE-amboseli`
- **Data:** 14 autosomal microsatellites (10 di-, 4 tetranucleotide), chromosomes assigned from the baboon linkage map (rogers-2000-linkage). Mean 7.7 alleles per locus, mean expected heterozygosity 0.678, no Wahlund effect (f = 0.011).
- **Methods:** Coalescent hierarchical Bayesian model (Beaumont 1999 extension): exponential change from ancestral size N1 to current N0 over time xa, strict stepwise mutation; locus-specific parameters drawn from log-normal distributions so outlier loci (selection or odd mutation) can be detected. Priors on size centred on a census-based guess (range about 3 × 10⁶ km², density 0.8 per km²). Five MCMC runs; Bayes factor for decline vs expansion.
- **Main findings:**
  1. Strong support for decline: Bayes factor about 9,999 (current size above ancestral in only 5 of 50,000 samples).
  2. Joint posterior mode log10 N0 = 3.36, log10 N1 = 4.24: about an eightfold contraction. Marginally, ancestral Ne 5,000–60,000 and current Ne 200–10,000.
  3. Timing is poorly resolved: mode about 30,000 years ago; unlikely more than 250,000 or less than about 1,000 years ago.
  4. Demographic parameters do not vary among loci, but mutation rates do (10- to 20-fold range between slowest and fastest loci).
  5. So these baboons did not share the late-Pleistocene expansion inferred for African humans and chimpanzees from mtDNA.
- **Caveats / notes:**
  - Single sample treated as a closed population; immigration and structure (hybrid zone, male dispersal) could mimic or mask demographic signals (our caveat; the authors argue against subdivision: no Wahlund effect, f = 0.011, and an onset well over 1,000 years ago).
  - Convergence was imperfect for N0 and time (Gelman–Rubin up to 1.15).
  - Timescale depends on assumed mutation rates and generation time.
  - Same microsatellite data as storz-2002-ne (which found NeI 2.2–7.2 times the current census). Genome-wide PSMC and ancestry results for yellow baboons came later (rogers-2019-genomes, wall-2016-amboseli).
- **Topics:** Amboseli, yellow baboon, demographic history, population decline, contraction, coalescent, hierarchical Bayesian model, MCMC, microsatellites, mutation rate variation, late Pleistocene, East Africa, effective population size
- **Source read:** full text (published version, PDF supplied)
- **Summary written:** 2026-12-18
