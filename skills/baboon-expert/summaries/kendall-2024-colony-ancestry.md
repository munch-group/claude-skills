# Kendall et al. 2024: global and local ancestry in the SNPRC olive–yellow colony

- **Citation:** [Kendall et al., 2024](https://doi.org/10.1371/journal.pone.0305157). Global and local ancestry estimation in a captive baboon colony. *PLoS ONE* 19: e0305157.
- **DOI:** 10.1371/journal.pone.0305157
- **Species:** P. anubis, P. cynocephalus and their crosses (captive).
- **Population / site:** Southwest National Primate Research Center (SNPRC), Texas. The colony was founded in the 1960s from 384 presumed-purebred Kenyan olive and yellow founders. The pedigree has >16,000 individuals over seven generations.
- **Sites:** `US-snprc`
- **Data:**
  - WGS of 881 animals (olive, yellow or cross; from 901 sequenced) mapped to Panubis1.0. BioProject PRJNA433868.
  - 756 low-coverage (~5×) and 145 high-coverage (~35×) genomes.
  - 96.2 M markers after filtering. After imputation, ~6.5–6.6 M common SNPs with no missing data.
- **Methods:**
  - Imputation and phasing compared between Beagle and SHAPEIT5/IMPUTE5 (pedigree-aware).
  - Global ancestry: supervised and unsupervised ADMIXTURE (K = 2). Local ancestry: RFMix, with Tractor "unkinking" to correct phase switches.
  - F1 hybrids and a parent–offspring trio used to estimate errors.
  - FST; ancestry-informative marker (AIM) panel; genetic maps lifted from the wall-2022-recombination map.
- **Main findings:**
  1. PCA of 26 purebred founders: PC1 (24.5%) separates olive from yellow; PC2 captures diversity within olive. Olive founders are more diverse than yellow.
  2. Pedigree errors are common:
     - 101 animals have species labels that disagree with their genomic ancestry.
     - 50 "olive" animals have <90% olive ancestry.
     - Some "crosses" are >99% one species, and one "olive" (1X4384) is purebred yellow, matching robinson-2019-colony.
     - Only 26 founders are unadmixed (unsupervised ADMIXTURE). Local ancestry suggests some yellow founders may carry olive segments, possibly from wild hybridisation (vilgalys-2022-selection); the authors cannot exclude local-ancestry errors.
  3. Agreement between methods:
     - ADMIXTURE vs RFMix global ancestry: R² 0.92 (Beagle) and 0.89 (SHAPEIT5). RFMix gives systematically higher olive ancestry, especially at low olive ancestry.
     - The choice of ancestry software matters more than the phasing pipeline (between-pipeline R² 0.998 and 0.990).
  4. Phasing:
     - SHAPEIT5/IMPUTE5 recovers more markers (+18.9% vs +17.3%) and makes fewer phase-switch errors because it uses the pedigree.
     - Two rounds of RFMix with Tractor unkinking reduce local-ancestry switches by 35% (Beagle) and 23% (SHAPEIT5) relative to the first RFMix output.
     - In the trio, 3.55% of markers show Mendelian-inconsistent local ancestry.
  5. Olive vs yellow among the 9+9 purebred founders: weighted FST = 0.397, with 27,940 fixed differences. A panel of 1,747 AIMs reproduces genome-wide ancestry (R² 0.955 in the colony; 0.997 in wild olive and yellow).
  6. Released resources: phased and imputed VCFs, genetic maps (PLINK and SHAPEIT5 formats, Panubis1.0), the fixed-marker list and the AIM panel (Zenodo).
- **Caveats / notes:**
  - Only 9 unadmixed yellow animals were available as reference, which limits local-ancestry accuracy.
  - The colony's founder effects and breeding experiments make it unrepresentative of wild populations.
- **Topics:** captive colony, SNPRC, olive–yellow hybrids, global ancestry, local ancestry, RFMix, ADMIXTURE, imputation, phasing, pedigree errors, FST, ancestry-informative markers, genetic map, resource
- **Source read:** full text (PMC, published version)
- **Summary written:** 2026-12-17
