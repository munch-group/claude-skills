# Chiou et al. 2021: genome-wide ancestry in the Kafue Kinda × chacma hybrid zone

- **Citation:** [Chiou et al., 2021](https://doi.org/10.1111/mec.15858). Genome-wide ancestry and introgression in a Zambian baboon hybrid zone. *Molecular Ecology* 30: 1907–1920.
- **DOI:** 10.1111/mec.15858
- **Species:** P. kindae × P. ursinus griseipes (grey-footed chacma).
- **Population / site:** Kafue River Valley, central Zambia, sampled 2006–2015.
  - Pure Kinda: Chunga (n = 71, blood), 20–30 km north of the nearest admixed animals.
  - Mwengwa Rapids (mostly Kinda phenotype); mixed groups along the zone: Malala Camp, Musa Bridge, Top Musa, North Nkala Road, Ngoma Airstrip.
  - Mostly chacma: Dendro Park, Nanzhila Plains.
  - Pure chacma references: Choma and Lower Zambezi NP, far from the zone.
- **Sites:** `ZM-choma` (1 site), `ZM-kafue` (9 sites), `ZM-lower-zambezi` (1 site) — 11 sampling sites in all: `scripts/geo.py paper chiou-2021-kafue`
- **Data:** ddRADseq of 129 animals (123 after QC); faecal DNA enriched with FecalSeq. The final LD-pruned set is 14,642 SNPs in Methods; the abstract and Results say 14,962. Mean depth 41.9×. Mapped to Panu_2.0.
- **Methods:**
  - Population structure: MDS and ADMIXTURE (best K = 2). The Q value is used as a hybrid index (0 = Kinda, 1 = chacma).
  - Marker comparison: autosomal ancestry compared with earlier mtDNA (n = 141) and Y (n = 70) ancestry from jolly-2011-kafue. Two approaches were used, grid-cell matching and kriging interpolation, each tested with Wilcoxon signed-rank tests.
  - Introgression outliers: Bayesian genomic clines (bgc; α = cline shift, β = cline steepness) for 2,249 genes, using 69 pure Kinda, 20 pure chacma and 34 admixed animals.
  - Enrichment: GO (topGO) and PANTHER pathways.
- **Main findings:**
  1. The ancestry cline is wide, spanning at least 100 km north–south. The midpoint is near Malala Camp by Lake Itezhi-Tezhi, where baboons are phenotypically intermediate but look more Kinda. South of the lake, groups mix pure and admixed chacma.
  2. Autosomal ancestry matches mtDNA ancestry. Y ancestry differs significantly from both (it is more Kinda), meaning the Kinda Y chromosome has spread further across the species boundary than mtDNA or autosomes. This is consistent with Kinda-male-biased reproductive success in hybridization. The authors also offer a neutral explanation: higher male reproductive variance lowers Y Ne, so drift can shift Y frequencies a lot; and the Y excess may mean too little time has passed for nuclear swamping.
  3. Genomic clines: 3 genes show excess Kinda ancestry (negative α): AMPH, KMT2E and LY96. 52 genes show excess chacma ancestry (positive α), but this count may be inflated by bgc's lower hybrid-index estimates. 5 genes show steep clines (positive β).
  4. The JAK/STAT pathway shows restricted introgression overall. Immune-related sets (toll-like receptor pathway, blood coagulation, LY96) show enhanced or directional introgression, echoing findings in humans and other species.
  5. The sperm-tail gene ODF2 shows enhanced introgression with excess chacma ancestry.
- **Caveats / notes:**
  - RADseq gives sparse genomic coverage. Faecal samples are anonymous.
  - The Kinda reference is much larger than the chacma reference (69 vs 20 pure), which affects the bgc α results.
  - Gene-level enrichment tests were exploratory, with no multiple-testing correction across terms.
  - The authors discuss explanations for the Y result from Jolly et al. 2011: obstetric mismatch, or Kinda males' "sneak" mating.
  - Body-mass context: adult Kinda males weigh about 53% and Kinda females about 74% of their chacma counterparts.
- **Topics:** hybrid zone, Kafue, Kinda × chacma, Zambia, Y chromosome introgression, sex-biased gene flow, genomic clines, bgc, ddRADseq, FecalSeq, ODF2, immune introgression, JAK/STAT
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
