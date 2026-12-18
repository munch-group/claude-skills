# Jordan et al. 2018: whole-genome Alu insertion phylogeny of Papio

- **Citation:** [Jordan et al., 2018](https://doi.org/10.1186/s13100-018-0118-3). A computational reconstruction of Papio phylogeny using Alu insertion polymorphisms. *Mobile DNA* 9: 13.
- **DOI:** 10.1186/s13100-018-0118-3
- **Species:** All six Papio species, two individuals each. Outgroup: rhesus macaque (the Mmul8.0.1 reference animal).
- **Population / site:** Baboon Genome Analysis Consortium WGS panel (the same animals as rogers-2019-genomes), downloaded from SRA.
- **Sites:** none (no field locality)
- **Data:** 187,379 Alu insertions present in Papio but absent from the rhesus reference.
- **Methods:**
  - A new split-read pipeline detects non-reference Alu insertions. Reads were mapped to rhesus so that no Papio species is favoured as the reference.
  - All 31 possible basal-divergence models were scored by the number of discordant insertions (z-score).
  - Dollo parsimony tree with 10,000 bootstraps.
  - Clustering of insertion presence/absence patterns.
- **Main findings:**
  1. The best basal model is north (papio, anubis, hamadryas) vs south (cynocephalus, ursinus, kindae). 123,120 insertions (~66%) are concordant with it and 64,259 (~34%) discordant.
  2. The Dollo tree from the concordant insertions has 100% bootstrap support at every node (CI = 0.703, HI = 0.297).
  3. Within-clade support from insertions shared by exactly two species of a clade (the topology itself is shown in Fig. 2):
     - North: anubis+papio 52% (1,613 loci), anubis+hamadryas 34%, papio+hamadryas 14%.
     - South: ursinus+kindae 43% (1,766), cynocephalus+ursinus 36%, kindae+cynocephalus 28% (as printed; the percentages sum to more than 100).
  4. Species-indicative insertions (present in both animals of a species and in no other): kindae 12,891, papio 10,873, ursinus 9,545, hamadryas 8,060, anubis 4,645, cynocephalus 2,794. The authors use the Kinda count to support species status.
  5. Kinda shares the most insertions with the northern clade of any southern species (11,286 elements). Every northern species shares more low-frequency insertions with Kinda than with yellow and chacma combined. The authors attribute discordant insertions to incomplete lineage sorting or hybridisation without separating them (our note: consistent with the Kinda admixture in rogers-2019-genomes, which this paper does not cite).
  6. The largest single cluster, 32,156 insertions, is shared by all six species.
- **Caveats / notes:**
  - Only two animals per species, all from the 2019 consortium panel. The discordant third of insertions could reflect ILS or admixture and was not resolved.
  - With an olive-derived reference, insertions would be biased towards anubis; mapping to rhesus avoids that bias.
  - Related Batzer-lab Alu papers: walker-2017-alu-species, steely-2017-alu-structure, steely-2018-alu-subfamilies and walker-2019-alu-gelada.
- **Topics:** Alu, retrotransposons, transposable elements, phylogeny, phylogenomics, Dollo parsimony, north–south split, Kinda, reticulation, method, bioinformatics pipeline
- **Source read:** full text (PMC, published version)
- **Summary written:** 2026-12-17
