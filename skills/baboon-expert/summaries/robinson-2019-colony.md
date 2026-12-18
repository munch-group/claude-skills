# Robinson et al. 2019: 100 high-coverage genomes from the SNPRC baboon colony

- **Citation:** [Robinson et al., 2019](https://doi.org/10.1101/gr.247122.118). Analysis of 100 high-coverage genomes from a pedigreed captive baboon colony. *Genome Research* 29: 848–856.
- **DOI:** 10.1101/gr.247122.118
- **Species:** P. anubis, P. cynocephalus and hybrids (captive).
- **Population / site:** SNPRC, San Antonio. Founded in the 1960s from about 200 wild-caught olive and yellow baboons from southern Kenya, near the olive–yellow admixture zone. The pedigree has 16,973 individuals born 1966–2015 over seven generations.
- **Sites:** `US-snprc`
- **Data:**
  - WGS of 100 animals (21–42×, mean 33.5×): 33 founders and 67 captive-born descendants. Mapped to Panu_2.0, with liftOver chains to Panu_3.0.
  - 56.4 M raw SNPs; 20.35 M high-quality biallelic autosomal SNPs, >10.5 M of them common among founders.
  - Per-individual heterozygosity 1.16–3.03 per kb.
- **Methods:**
  - LD-based recombination map from 24 olive founders (LDhelmet; block penalty 5).
  - PCA, identity-by-state clustering, ADMIXTURE and projection.
  - Pedigree inbreeding coefficient (Fped) vs runs of homozygosity (FROH).
  - Infant mortality by inbreeding status; counts of rare loss-of-function (LOF) variants.
- **Main findings:**
  1. Genetic map: mean ρ ≈ 3.55 × 10⁻³ per bp (the text's "~3.55 per kilobase"). There are 45 implausible windows with ρ >100× the mean, versus 10 in macaque and 21 in human datasets processed the same way. The excess points to Panu_2.0 assembly errors: 11 of 20 large Hi-C syntenic differences show a "hotspot" at a breakpoint.
  2. Founders:
     - 24 are genetically olive and 7 yellow (ADMIXTURE K = 2). There is no recent hybrid ancestry among founders.
     - Founder 1X3576 is olive but was labelled yellow.
     - Two "olive" founders are PCA outliers (1X0812, 1X4384), and 1X4384 is closer to yellow. Later work traced 1X0812's distinctness to hamadryas ancestry (mercuri-2025-colony-ancestry).
     - Olive–yellow FST = 0.366, with >24,000 fixed ancestry-informative markers and >620,600 SNPs with FST > 0.8.
  3. Record errors: 9 of 91 non-outlier animals (10%) were mislabelled for species or admixture status. Recorded sex was always correct.
  4. Inbreeding:
     - 1,700 pedigree members have Fped > 0, mostly 0.125 (half-sibling or avuncular matings, n = 783) or 0.25 (parent–offspring, n = 285); the maximum is 0.406.
     - FROH exceeds Fped in 79% of animals.
     - One animal with Fped 0.125 had no ROH; housing records confirmed its pedigree was wrong.
     - Olive and yellow founders both show ROH signatures of inbreeding; olive founders have significantly more and longer ROH than non-inbred colony-born olives, consistent with nonrandom mating in the wild.
  5. Infant mortality on the day of birth is 23.0% in inbred vs 16.1% in non-inbred animals (n = 13,313; OR 1.57; P = 5.2 × 10⁻¹¹). There is no difference later in the first month.
  6. Inbred animals carry the same number of rare LOF alleles but more homozygous rare LOF genotypes, entirely within ROH.
- **Caveats / notes:**
  - The genetic map is in ρ units on the outdated Panu_2.0; superseded by wall-2022-recombination on Panubis1.0.
  - Founders were chosen for their large contributions to the colony, not at random.
  - Extended to 881 animals by kendall-2024-colony-ancestry. See also galezo-2022-inbreeding for inbreeding in wild Amboseli.
- **Topics:** captive colony, SNPRC, whole-genome sequencing, variant catalogue, recombination map, LDhelmet, assembly errors, ancestry, pedigree errors, inbreeding, runs of homozygosity, inbreeding depression, infant mortality, loss-of-function variants, resource
- **Source read:** full text (PMC, published version; OA)
- **Summary written:** 2026-12-17
