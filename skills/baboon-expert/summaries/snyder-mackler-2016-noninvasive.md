# Snyder-Mackler et al. 2016: genome-wide capture from faeces and low-coverage paternity (WHODAD)

- **Citation:** [Snyder-Mackler et al., 2016](https://doi.org/10.1534/genetics.116.187492). Efficient genome-wide sequencing and low-coverage pedigree analysis from noninvasively collected samples. *Genetics* 203.
- **DOI:** 10.1534/genetics.116.187492
- **Species:** P. cynocephalus (Amboseli; admixed yellow), plus 8 P. papio faecal samples as a cross-species test.
- **Population / site:** Amboseli Baboon Research Project, Kenya. 54 individually known animals: 52 in two capture rounds plus two (LIT, HAP) with paired blood DNA. 48 of the 54 are members of one independently built extended pedigree or unrelated males. With 8 Guinea baboons, 62 animals in all.
- **Sites:** `KE-amboseli`
- **Data:** Faecal DNA (fDNA) with ~2% endogenous baboon DNA on average (0.19–8.37% by qPCR). Two capture rounds: 24 and 28 samples. Mapped to Pcyn1.0 (33,120 contigs).
- **Methods:**
  - In-house biotinylated RNA baits transcribed from the blood DNA of one olive baboon (P. anubis) unrelated to the samples, so cross-species baits work. A duplex-specific nuclease (DSN) step removes repetitive, low-complexity templates (multi-mapping reads fall from 19.2% to 7.5%).
  - Hybridisation capture of faecal DNA, then low-coverage sequencing.
  - Genotypes compared with blood DNA.
  - Relatedness by lcMLkin.
  - New paternity software WHODAD for genotype-uncertain, low-coverage data.
- **Main findings:**
  1. Enrichment:
     - Capture 1: mean ~40× for mapped reads but only 9.6× after removing duplicates; 0.20× coverage.
     - Improved capture 2: mean 18× (up to ~40×) enrichment of unique mapped reads; 0.73× mean coverage from ~5.7 Gb of sequencing; PCR duplicates fall from 72% to 37%.
     - Precapture endogenous DNA content predicts success (r = 0.80). Samples with <2% endogenous DNA still enrich (mean ~25× in capture 2, ~11× in capture 1).
     - Faecal samples now need only ~2× the sequencing of blood samples, versus 50–100× without capture.
  2. Accuracy:
     - Faecal and blood genotypes are concordant at 86.5% (LIT) and 77% (HAP) of sites. Most discordance is low-coverage heterozygote dropout, and 99.6–99.8% of calls are allele-compatible.
     - Self-matches are clearly identified (k0).
     - Estimated relatedness correlates with pedigree relatedness (r = 0.73).
  3. Paternity with WHODAD:
     - 12 of 15 trios (80%) assigned to the pedigree father; the 3 failures had 0.04–0.17× coverage.
     - Without maternal data, 22 of 27 (81%) correct. A wrong male was never assigned when the true father was among candidates.
     - With the true father removed, 3 of 27 were wrongly assigned to a close relative (half-brother or son).
     - Mapping to the macaque genome gives similar accuracy (21 vs 22 of 27).
  4. Cost ≈ US$60 per sample before sequencing; ~$29 for a pool of 10 samples with homemade SPRI beads and pooling before hybridisation (an estimate).
- **Caveats / notes:**
  - Low coverage limits per-site genotypes; GC bias arises at bait construction and/or sequencing, not at hybridisation.
  - Methods paper. Foundation for faecal genomics in baboons (chiou-2018-fecal-enrichment uses methylation-based enrichment instead).
- **Topics:** noninvasive genetics, faecal DNA, hybridisation capture, low-coverage sequencing, paternity, pedigree reconstruction, relatedness, Amboseli, method, WHODAD, Guinea baboon
- **Source read:** full text (PMC, published version)
- **Summary written:** 2026-12-17
