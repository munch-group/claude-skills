# Mercuri et al. 2025: hamadryas and other unexpected ancestry in the SNPRC colony

- **Citation:** [Mercuri et al., 2025](https://doi.org/10.1002/ajp.70096). A reassessment of the genomic ancestry of the world's largest captive baboon colony. *American Journal of Primatology* 87: e70096.
- **DOI:** 10.1002/ajp.70096
- **Species:** Captive P. anubis × P. cynocephalus colony, compared with all six Papio species.
- **Population / site:** SNPRC, San Antonio. Colony history:
  - Founded in 1958 at SFRE.
  - 1972 breeding programme of 250 females, then classified as P. cynocephalus. P. papio and P. anubis were also present in 1974.
  - 1979 programme: 427 animals including 247 imported from Kenya, 87% recorded as anubis.
  - Today ~1,000 pedigreed animals.
- **Sites:** `US-snprc`
- **Data:**
  - WGS of 881 colony animals (kendall-2024-colony-ancestry), including the 33 high-coverage founders of robinson-2019-colony.
  - 812 assembled mitogenomes.
  - A Papio diversity panel (PDP) of 13 genomes from sorensen-2023-coancestry (10), wall-2016-amboseli (1) and Chiou et al. 2022 (2 hamadryas); reference mitogenomes from Zinner, Rogers 2019, Roos 2021 and others.
- **Methods:**
  - Mitogenome phylogeny.
  - ADMIXTURE with K = 5 as the working level, plus projection of non-founders.
  - PANE (PCA-based NNLS ancestry estimation) with 6 PCs and a >0.10 threshold.
  - KING kinship.
  - Validation sets: re-called SNVs (Set A); high-depth only, with RFMix comparison (Set B).
- **Main findings:**
  1. mtDNA:
     - All colony mitogenomes fall in clade G. 97% (786) group with East African anubis/cynocephalus.
     - 26 (3%) carry hamadryas mitogenomes from at least four distinct lineages. Among them is founder 1X0812, the PCA outlier "olive" founder of Robinson et al. 2019.
  2. Founders: 1X0812 has ~0.19 hamadryas ancestry (K = 5); every other founder has <0.05 non-anubis/yellow ancestry. 1X0812 plots near Ethiopian anubis, which also carry hamadryas ancestry.
  3. Whole colony:
     - Mean anubis ancestry is ~0.80–0.81 and cynocephalus ~0.14. These two together are ≥0.67 in every animal.
     - Minor ancestries average ~0.06 (hamadryas ~0.03, papio ~0.02–0.03, kindae/ursinus <0.01–0.01).
     - With PANE, 13 animals have >0.10 hamadryas ancestry and two each have >0.10 papio, kindae or ursinus.
     - Altogether 42 animals (~5%) show unexpected ancestry, by nuclear fraction ≥0.10 and/or hamadryas mtDNA.
  4. Kinship: animals with high hamadryas ancestry have many relatives in the colony, forming two kin groups that match the mtDNA clusters. Animals with papio, kindae or ursinus ancestry are isolated or related only to each other.
  5. Validation:
     - ADMIXTURE and PANE agree for anubis and yellow ancestry (R² >0.99) and with Kendall et al.'s supervised ADMIXTURE, although this study estimates lower yellow ancestry.
     - RFMix confirms hamadryas ancestry in 1X0812 (0.18) and 1X0356 (0.11), but gives 0.06 for 1X2124 (vs 0.12).
  6. Interpretation: most hamadryas ancestry probably predates the colony, entering through admixed wild-caught founders, perhaps from an Awash-like anubis × hamadryas zone. The pre-1979 colony history, with mixed species, may also have contributed.
- **Caveats / notes:**
  - The authors stress that the estimates indicate presence rather than exact amounts. Counts between 0.05 and 0.10 vary by method.
  - Kendall et al. imputed low-coverage genomes using only anubis and yellow references, which could bias against detecting other ancestries. The signal survived nonetheless.
  - Y-chromosome analysis is suggested (mutti-2023-ystr).
  - Practical point: biomedical users of SNPRC baboons should not assume pure anubis/yellow two-way ancestry.
- **Topics:** captive colony, SNPRC, ancestry, hamadryas introgression, mitogenomes, ADMIXTURE, PANE, RFMix, founders, pedigree, colony history, biomedical resource
- **Source read:** full text (PMC, published version; OA)
- **Summary written:** 2026-12-17
