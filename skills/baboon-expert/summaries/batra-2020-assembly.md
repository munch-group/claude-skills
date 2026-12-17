# Batra et al. 2020: Panubis1.0, a de novo olive baboon assembly

- **Citation:** [Batra et al., 2020](https://doi.org/10.1093/gigascience/giaa134). Accurate assembly of the olive baboon (Papio anubis) genome using long-read and Hi-C data. *GigaScience* 9: giaa134.
- **DOI:** 10.1093/gigascience/giaa134
- **Species:** Papio anubis.
- **Population / site:** One animal (ID 15944) from the SNPRC pedigreed colony, San Antonio. For validation: a sequenced pedigree (sire 10173 with 9 offspring) and 24 unrelated olive baboons from the same colony.
- **Sites:** `US-snprc`
- **Data:** 10x Genomics linked reads (~60×), Oxford Nanopore long reads (~15×), Illumina PE150 (~60×), Hi-C (~15×, Phase Genomics), Bionano optical maps.
- **Methods:** Supernova assembly of the linked reads, split into contigs. Then scaffolding and gap closing with Nanopore reads (LR_Scaf, LR_Gapcloser), Pilon polishing, Hi-C scaffolding (3d-dna) with manual correction in Juicebox, and BUSCO. Panu_3.0 errors were checked against Bionano maps, pedigree crossovers (≥3 crossovers at a breakpoint among 18 meioses taken as evidence of misassembly) and LDhelmet recombination maps (synteny break flagged if total ρ > 500 and ρ/bp > 0.2 near the breakpoint).
- **Main findings:**
  1. Panubis1.0: ~2.87 Gb, contig N50 ~1.46 Mb (Panu_3.0: ~139 kb) and scaffold N50 ~140 Mb (Panu_3.0: ~586 kb). There is a single scaffold for each of the 20 autosomes and for the X, holding 95.14% of sequence. Gaps are <0.1%.
  2. Panu_3.0 is reference-guided: its scaffolds were placed on rhesus chromosomes, so baboon–rhesus synteny differences became assembly errors. There are 12 large (>100 kb) differences where Hi-C supports Panubis1.0; for 11 of them at least one independent line of evidence agrees. A further set of large inversions is unresolved.
  3. An ~8 Mb scaffold represents part of the Y chromosome. Its synteny with the rhesus Y is about as conserved as chimpanzee–human Y synteny.
  4. RefSeq annotation: 21,087 protein-coding and 11,295 non-coding genes. RNA-seq mapping rose to 88% (from 80% on Panu_3.0). BUSCO completeness is the same as Panu_3.0 (83.4%).
  5. Panubis1.0 numbers chromosomes chr1–chr20 by decreasing scaffold length, which differs from Panu_3.0 numbering.
- **Caveats / notes:**
  - Chromosome numbering differs between Panu_3.0 and Panubis1.0, so watch for this when comparing coordinates across papers. Rogers et al. 2019 and Sørensen et al. 2023 used Panu_3.0.
  - The paper notes that Panu_3.0 was informally embargoed from 2008 to 2019.
  - Some inversion differences are unresolved, and the Y assembly is partial.
- **Topics:** reference genome, Panubis1.0, Panu_3.0 misassembly, long reads, Hi-C, linked reads, Y chromosome, SNPRC colony, chromosome numbering, LDhelmet, pedigree crossovers
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
