# Mutti et al. 2023: Y-chromosome STRs recovered from Papio and gelada genomes (TYpeSTeR)

- **Citation:** [Mutti et al., 2023](https://doi.org/10.1038/s41598-023-40931-x). Assessing the recovery of Y chromosome microsatellites with population genomic data using Papio and Theropithecus genomes. *Scientific Reports* 13: 13839.
- **DOI:** 10.1038/s41598-023-40931-x
- **Species:** All six Papio species and T. gelada. Macaca mulatta used as a distant reference.
- **Population / site:**
  - Screening panel: 55 Papio genomes (mean 26×) from published sources, including the SNPRC colony and the Baboon Genome Project, plus new Y data for one Namibian P. ursinus and two P. papio.
  - Low-coverage set: 225 Amboseli and nearby males (~1×).
  - 68 gelada genomes.
- **Sites:** `KE-amboseli`, `US-snprc`
- **Data:**
  - Panubis1.0 Y chromosome (NC_044997.1). It has a single pseudoautosomal region (PAR) of ~1.05 Mb.
  - 292 tandem repeats found on the Y. 92 loci selected (3–6 bp motif, ≥8 repeats, variable region ≤100 bp, outside the PAR).
  - 9 female Papio genomes (plus 33 gelada females) used to check male specificity.
- **Methods:**
  - Tandem Repeats Finder for discovery; HipSTR genotyping in haploid mode.
  - Validation by phylogeny (Bruvo distance, UPGMA) and by paternal pedigrees (SNPRC three generations; 77 Amboseli males in 23 families).
  - Comparison with STRs discovered on the macaque Y.
  - In-silico PCR primer design.
  - Released as the TYpeSTeR pipeline.
- **Main findings:**
  1. 66 Papio Y-STRs pass all filters, with almost no reads mapping in females.
     - Y-STR diversity: 0.584 overall; hamadryas lowest (0.126); anubis 0.439; cynocephalus 0.370.
     - Haplotypes cluster by species and recover the north–south split.
     - Possible Y structural variants: a ~0.3 Mb deletion (3.5–3.8 Mb) in chacma, and a 4.4–5.7 Mb deletion in 2 of 16 hamadryas.
  2. Species labels:
     - The Y confirms that colony animal 1X3576 is olive (it had been labelled yellow).
     - "Olive" founder 1X4384 carries a yellow Y.
     - One hamadryas (SAMN20949838) carries an olive-type Y, a sign of recent hybridisation.
  3. Pedigree validation: 3 generations of SNPRC anubis males are fully concordant. In low-coverage Amboseli families, 2.5% of comparisons (7/282) mismatch. At ≥3× coverage, >75% of loci are genotyped.
  4. Amboseli low-coverage males: 68% of Y haplotypes are significantly closer to yellow and 22% to olive. Every Amboseli male with an olive-type Y is a "recent hybrid" in the vilgalys-2022-selection classification.
  5. Gelada: 49 of the 92 Papio-discovered loci work, and 25 are polymorphic. They separate the Northern and Central gelada populations.
  6. Reference distance: the macaque reference retains fewer loci (43% vs 71%) with fewer variable sites, but still recovers species clusters (though not the north–south split). Three loci across both references are homologous to human Y-STRs: DYS565 (Papio and Macaca sets), DYS495 (Papio set only) and DYS391 (Macaca set only).
  7. In silico, of 74 loci with primer pairs, 7 give locus-specific products and 44 do so if off-target amplicons >10 kb are tolerated, making faecal and noninvasive genotyping feasible. The previously used Papio Y-STR DYS576 is too long for short reads.
- **Caveats / notes:**
  - STRs are unreliable for deep topology, and sampling is uneven (one Kinda, two chacma).
  - Comes from the Capelli group, with Ferreira da Silva and Minhós as coauthors. The resource could be used to study male-mediated gene flow; mercuri-2025-colony-ancestry proposes Y analysis for exactly this.
- **Topics:** Y chromosome, microsatellites, STR, male-mediated gene flow, method, bioinformatics pipeline, low-coverage genomes, Amboseli, SNPRC, gelada, pedigree validation, noninvasive genetics, structural variation
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
