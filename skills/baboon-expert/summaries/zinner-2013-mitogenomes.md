# Zinner et al. 2013: baboon phylogeny from complete mitochondrial genomes

- **Citation:** [Zinner et al., 2013](https://doi.org/10.1002/ajpa.22185). Baboon phylogeny as inferred from complete mitochondrial genomes. *American Journal of Physical Anthropology* 150: 133–140.
- **DOI:** 10.1002/ajpa.22185
- **Species:** All six Papio species: 10 individuals covering the seven mtDNA haplogroups A–G of zinner-2009-phylogeography. Outgroups give 18 sequences in total.
- **Population / site:** Faecal samples from earlier studies (zinner-2009-phylogeography, keller-2010-southern), chosen at random within each haplogroup and identified by morphology and provenance.
- **Sites:** `CI-comoe`, `ET-managasha` (1 site), `NG-gashaka` (1 site), `SN-niokolo-koba` (1 site), `TZ-mikumi` (1 site), `ZA-blyde`, `ZA-dehoop` (1 site), `ZM-kasanka` (1 site), `ER.furrus`, `TZ.amani-south-of-tunduru` — 8 sampling sites in all: `scripts/geo.py paper zinner-2013-mitogenomes`
- **Data:** Complete mitogenomes amplified from faecal DNA in 5–25 overlapping nested PCR fragments (Sanger). Two datasets:
  - mtDNA1: 16,055 bp, whole genome minus poorly aligned sites.
  - mtDNA2: 10,854 bp, the 12 heavy-strand protein-coding genes.
- **Methods:** Bayesian and ML trees, with tests of alternative topologies. Bayesian relaxed-clock dating with external primate calibrations.
- **Main findings:**
  1. The topology matches the Brown-region/cytb tree, but with mostly strong support (BP 99–100, PP 1.0). Paraphyly of most species is confirmed. Numts and ILS are argued unlikely, since the discordance is geographic; introgressive hybridisation is favoured.
  2. Two relationships remain unresolved:
     - P. ursinus South (haplogroup A) is placed as sister to all other baboons, but with weak support (BP 60–63). An initial south–north split or a trichotomy cannot be rejected.
     - The order among olive West1, olive West2 and Guinea is unresolved.
  3. Branching order otherwise: southern clade, Kinda, then n chacma + s yellow. Northern clade: NW (olive West1, olive West2 + Guinea) vs NE (n yellow, then E olive + hamadryas).
  4. Dates are slightly younger than in 2009, with credibility intervals narrowed to <55% of their earlier width:
     - Radiation into the seven haplogroups began 1.96–2.21 Ma and ended 0.68–0.74 Ma.
     - NE–NW split: 1.50 (mtDNA1) or 1.34 Ma (mtDNA2), with a CI width of ~0.47 Ma vs 1.15 Ma before.
     - Haplogroup B (n chacma vs s yellow): 0.68–0.74 Ma.
     - Lineages within G: 0.31–0.39 and 0.16–0.23 Ma.
  5. A southern African origin of Papio is supported. The dates do not contradict the idea that divergences track Pleistocene savannah expansion and retreat.
- **Caveats / notes:**
  - Ten mitogenomes, one per lineage, so within-lineage diversity is not sampled. mtDNA says nothing direct about species status; nuclear data are needed (later: rogers-2019-genomes, sorensen-2023-coancestry).
  - Samples: one faecal sample per lineage from 10 sites with coordinates (Table 1). Table 1 labels the De Hoop chacma haplogroup B and the Blyde River chacma A, which looks swapped: De Hoop is in the southern (A) range and Blyde River in the northern (B) range. "Amani" is Amani south of Tunduru, southern Tanzania (as in zinner-2015-eastafrica).
- **Topics:** mitogenomes, mtDNA phylogeny, divergence dating, paraphyly, introgressive hybridisation, southern African origin, haplogroups, faecal DNA, all Papio species
- **Source read:** full text (PMC copy, likely author manuscript)
- **Summary written:** 2026-12-17
