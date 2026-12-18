# Vilgalys et al. 2022: selection against anubis introgression in the Amboseli hybrid population

- **Citation:** [Vilgalys et al., 2022](https://doi.org/10.1126/science.abm4917). Selection against admixture and gene regulatory divergence in a long-term primate field study. *Science* 377: 635–641.
- **DOI:** 10.1126/science.abm4917
- **Species:** P. cynocephalus × P. anubis.
- **Population / site:**
  - Amboseli, Kenya: 442 animals born 1969–2016, about 9 generations of hybrids.
  - References with minimal admixture: Mikumi (Tanzania) yellow, Maasai Mara anubis and the SNPRC anubis founders. Aberdares (central Kenya) anubis are included but carry some yellow ancestry.
  - Captive: 33 SNPRC animals (31 founders) and 6 WNPRC animals.
- **Sites:** `KE-aberdares`, `KE-amboseli`, `KE-masai-mara`, `TZ-mikumi`, `US-snprc`, `US-wanprc`
- **Data:**
  - New resequencing of 430 wild baboons: 17 high-coverage (mean 22.5×) and 413 low-coverage (mean 1.04×).
  - Plus published genomes from Amboseli (22), Mikumi (5), Maasai Mara (7) and Aberdares (2), and the 39 captive genomes.
  - Blood RNA-seq for 145 individuals (157 samples).
  - 50 years of field data: immigration, pedigrees, demography.
- **Methods:**
  - LCLAE (local ancestry from genotype likelihoods, suited to low coverage); f4-ratio and IBDMix checks.
  - DATES admixture dating.
  - Correlations of anubis ancestry (250-kb windows) with yellow–anubis fixed differences, B statistic (linked selection) and recombination rate, mirroring human–Neanderthal analyses.
  - Stratification of recent vs historical hybrids.
  - Local-ancestry eQTL-style analysis.
  - Elastic-net prediction of the introgression landscape.
  - Temporal change in ancestry, 1979–2020.
- **Main findings:**
  1. Admixture:
     - Every Amboseli baboon is admixed: mean 30–37% genome-wide anubis ancestry (±10% SD). This matches f4-ratio estimates to within 2%, so it reflects admixture, not incomplete lineage sorting.
     - Mean ancestry rose by 11.8% between 1971 and 2020.
     - Animals with no observed anubis ancestors are still admixed: 214 "historical" hybrids vs 188 "recent" hybrids (an anubis-like immigrant ancestor within 7 generations).
     - Historical admixture is dated to ~283 (±242) generations ago.
     - One immigrant male was very yellow-like (78.8% yellow): gene flow is ongoing from both sides.
  2. The SNPRC "yellow" colony founders carry ~17% anubis ancestry, previously thought to be unadmixed. Gene flow is common across East African baboons.
  3. Selection against introgression, paralleling archaic introgression in humans:
     - Less anubis ancestry where yellow–anubis divergence is high (ρ = −0.119; 6.7% less in the most vs least diverged percentile).
     - Less where linked selection is strong (B statistic ρ = 0.168).
     - Less in low-recombination regions (ρ = 0.127; similar to Neanderthal 0.17 and Denisovan 0.14).
     - Per individual, ancestry is reduced by 7.03% in coding regions, 5.56% in promoters and 6.22% in enhancers.
     - These signals come from historical hybrids. Recent hybrids still carry long, unbroken haplotypes.
  4. Gene regulation:
     - Local ancestry predicts blood expression of 20.1% (2,046 of 10,192) of genes; global ancestry predicts none.
     - The top 15% of genes by ancestry effect on expression carry 1.5% less anubis ancestry than the bottom 15% (1.9% in historical hybrids). Introgressed alleles with large regulatory effects appear to be purged.
  5. Introgression is partly predictable:
     - Elastic-net test R = 0.254 (vs 0.014 for permuted data); better in historical (0.265) than recent hybrids (0.177).
     - Ancestry gains over 1979–2020 were larger in low-FST, high-recombination windows (small effects).
  6. Interpretation:
     - Subtle selection against hybrids despite no visible fitness costs (hybrids mature earlier and have higher mating success). Genomic signals like those from Neanderthal introgression need not mean near-incompatibility.
     - Hybridisation load is unlikely, since the two species have similar diversity. Incompatibilities, ecological selection or assortative mating (tung-2012-mating) are possible causes.
- **Caveats / notes:**
  - Small internal inconsistency: the recombination-rate P value is 1.48 × 10⁻³⁸ in the text vs 2.49 × 10⁻³⁸ in the Fig. 2 legend.
  - The expression component is blood-only. Functional and expression results are kept brief here, per this skill's scope.
  - The X chromosome and adaptive introgression are not analysed.
  - Related: wall-2016-amboseli (earlier genome-wide admixture), fogel-2021-affiliation, robinson-2019-colony, sorensen-2023-coancestry, wall-2022-recombination (recombination map used).
- **Topics:** hybridisation, admixture, selection against introgression, local ancestry, LCLAE, recombination, linked selection, B statistic, gene expression, Amboseli, anubis, yellow baboon, SNPRC colony admixture, Neanderthal analogy
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
