# Rogers et al. 2019: comparative genomics and population history of Papio

- **Citation:** [Rogers et al., 2019](https://doi.org/10.1126/sciadv.aau6947). The comparative genomics and complex population history of Papio baboons. *Science Advances* 5: eaau6947. (Baboon Genome Analysis Consortium; includes Munch, Schierup, Mailund.)
- **DOI:** 10.1126/sciadv.aau6947
- **Species:** All six: P. anubis, P. hamadryas, P. papio (northern clade); P. cynocephalus, P. ursinus, P. kindae (southern clade); Theropithecus gelada as outgroup.
- **Population / site:** Reference animal: female olive baboon of Kenyan ancestry from the SNPRC colony (ID 1X1155). Diversity panel: 15 baboons (2–4 per species; 9 wild-sampled, rest captive) plus 1 gelada. Includes two P. anubis from the Aberdare region, Kenya.
- **Sites:** `KE-aberdares`, `US-snprc`
- **Data:** Reference assembly Panu_3.0 (GCA_000264685.2; Sanger, 454, Illumina 85×, PacBio 12×; contig N50 149.8 kb; chromosomes placed using the rhesus macaque genome). Diversity panel sequenced at ~30.7× (Illumina); >54.6 M SNVs, >42.4 M variable within Papio. Lineage-specific Alu insertions.
- **Methods:** ML and Bayesian trees on concatenated SNVs (IQ-TREE, MrBayes); polymorphism-aware phylogenetics (PoMo); f4-statistics and admixture-graph fitting (own R package `admixture_graph`); CoalHMM for divergence and admixture times; PSMC; haplotype-block sharing for recent admixture; Bayesian concordance analysis (BUCKy) on 808 gene-free regions; Dollo parsimony on Alu insertions; gene-tree clustering of 2,201 genic regions with GO enrichment. Dating: mutation rate 0.9 × 10⁻⁸ per bp per generation, generation time 11 years; alternatively calibrated with a 2.0 Ma north-south split taken from mtDNA.
- **Main findings:**
  1. The deepest split is north (anubis, hamadryas, papio) vs south (cynocephalus, ursinus, kindae). Relationships within each clade differ between methods (see the paper's Table 1): the ML tree gives kindae-(cyno, ursinus), while PoMo and f-statistics give cyno-(kindae, ursinus). The Bayesian tree places kindae sister to the northern clade.
  2. Best-fitting admixture graph: P. kindae formed by admixture between a lineage related to P. ursinus (52%) and an unsampled, possibly extinct, northern-clade lineage (48%), about 100 ka by CoalHMM.
  3. P. papio is closest to P. anubis but received ~10% from an unsampled ancient northern lineage.
  4. One Aberdare P. anubis carries ~546 Mb of P. cynocephalus-derived DNA, consistent with admixture ~21 generations (~220 years) ago if a single pulse. The second Aberdare animal has fewer, shorter cynocephalus segments, suggesting older introgression. Admixture effects therefore extend >200 km north of the Amboseli hybrid zone.
  5. Unequal frequencies of the minor gene-tree topologies (BUCKy) and homoplasy in Alu characters point to reticulation, not ILS alone.
  6. PSMC: all species share one Ne trajectory before ~1.4 Ma (effectively one lineage). The P. papio ancestor shows a prolonged bottleneck from ~400 ka, and P. ursinus a species-specific bottleneck from ~400 ka. The authors speculate that a stronger Ne decline in the northern clade ~700–800 ka reflects northward range expansion from a southern origin.
  7. Recent AluY insertion rate is >4× higher in baboons and rhesus than in hominoids and ~3× higher than in Chlorocebus; 192,889 full-length AluY elements in P. anubis.
  8. Genic regions where P. cynocephalus haplotypes are discordant with the species tree are enriched for learning/memory, cognition, brain development and reproduction GO terms. Regions where P. anubis groups with southern haplotypes are enriched for organ-development terms.
- **Caveats / notes:** Small samples (2–4 per species). Dates depend on the assumed mutation rate and generation time, or on the 2.0 Ma mtDNA calibration. Panu_3.0 was later shown to have large misassemblies (see batra-2020-assembly). Sørensen et al. 2023 (sorensen-2023-coancestry) revisits this history with far more genomes. The authors say no single bifurcating tree describes Papio.
- **Topics:** reference genome, Panu_3.0, phylogenomics, admixture graph, f-statistics, CoalHMM, PSMC, ghost lineage, Kinda hybrid origin, Guinea baboon, Alu, Amboseli, Aberdare
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
