# Kos et al. 2021: WGS association for epileptic seizure in the SNPRC colony (RBFOX1)

- **Citation:** [Kos et al., 2021](https://doi.org/10.3389/fgene.2021.714282). Whole genome sequence data from captive baboons implicate RBFOX1 in epileptic seizure risk. *Frontiers in Genetics* 12: 714282.
- **DOI:** 10.3389/fgene.2021.714282
- **Species:** P. anubis and olive × yellow hybrids (captive).
- **Population / site:** SNPRC pedigreed colony, San Antonio. The same WGS archive as kendall-2024-colony-ancestry and robinson-2019-colony (BioProject PRJNA433868).
- **Sites:** `US-snprc`
- **Data:**
  - Veterinary records for 1,528 baboons: 3,389 seizure events in 1,098 animals.
  - Archived WGS (791 SRA runs, 788 animals downloaded). 90 animals had clinical histories, and 53 of them had scalp EEG.
  - Classification: 42 epileptic, 19 controls, 29 indeterminate. The association set was 54 case–control animals.
  - 5.6 M genic SNPs after QC.
- **Methods:**
  - Measured-genotype association in SOLAR with pedigree-based variance components.
  - (a) Candidate genes: 20,881 SNPs in 19 human genetic generalised epilepsy (GGE) genes; Li & Ji effective number of tests (2,686) with Bonferroni correction.
  - (b) 36,169 protein-altering SNPs genome-wide (snpEff).
  - STRING protein–protein interaction network and GSEA on the top hits.
- **Main findings:**
  1. Heritability of epileptic seizure ≈ 0.76–0.77, with an SE of the same size (p = 0.07), so it is not significant in this small sample. An earlier pedigree-only estimate in 1,400 animals was h² = 0.33.
  2. Candidate-gene hit: an intronic SNP in RBFOX1 (intron 3; chr20 of Panu; MAF 0.48).
     - Raw p = 5.92 × 10⁻⁶, Bonferroni-adjusted 0.016; β = 1.37.
     - A-allele frequency 0.64 in cases vs 0.10 in controls.
     - RBFOX1 is an RNA-binding splicing regulator of many epilepsy genes, and microdeletions in it are implicated in human epilepsy.
  3. Protein-altering scan: nothing genome-wide significant. The top hit was SYNE1 p.Glu2066Gln (p = 7.5 × 10⁻⁶).
  4. Enrichment among the top hits:
     - Protein–protein interaction network (441 genes, p < 0.01): enrichment p = 2.3 × 10⁻³. Its largest cluster is enriched for collagen-containing extracellular matrix (FDR 4.5 × 10⁻¹²).
     - GSEA: collagen formation (FDR 0.017) and ECM structural constituent (FDR 0.0072).
  5. The authors propose baboons as a natural model of GGE resembling juvenile myoclonic epilepsy.
- **Caveats / notes:**
  - A very small sample (54 animals) analysed as a preliminary candidate-gene study.
  - The heritability is reported as 0.76 (SE 0.77) in the abstract and 0.77 (SE 0.73) in the results.
  - No replication.
  - Included as an example of biomedical use of colony genomics. Functional follow-up is out of scope for this skill.
- **Topics:** captive colony, SNPRC, epilepsy, seizure, association study, RBFOX1, heritability, pedigree, SOLAR, biomedical model, whole-genome sequencing
- **Source read:** full text (PMC, published version; OA)
- **Summary written:** 2026-12-17
