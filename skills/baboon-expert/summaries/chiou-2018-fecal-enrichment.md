# Chiou & Bergey 2018: FecalSeq, methylation-based host-DNA enrichment from faeces

- **Citation:** [Chiou and Bergey, 2018](https://doi.org/10.1038/s41598-018-20427-9). Methylation-based enrichment facilitates low-cost, noninvasive genomic scale sequencing of populations from feces. *Scientific Reports* 8: 1975.
- **DOI:** 10.1038/s41598-018-20427-9
- **Species:**
  - Captive: P. anubis and hybrids (6 SNPRC animals).
  - Wild Zambian baboons: P. kindae × P. cynocephalus, P. ursinus griseipes, and P. kindae × P. ursinus griseipes.
- **Population / site:** 46 wild baboons in Zambia, faeces collected 2006–2015 from the Luangwa Valley, Lower Zambezi NP, Choma and Kafue NP. Plus 6 SNPRC animals, each with paired blood and faeces.
- **Sites:** `US-snprc`, `ZM-choma`, `ZM-kafue`, `ZM-lower-zambezi`, `ZM-luangwa`
- **Data:** ddRADseq libraries from MBD-enriched faecal DNA and from matched blood DNA; Illumina.
- **Methods:**
  - FecalSeq: an MBD2-Fc fusion protein bound to protein-A magnetic beads captures CpG-methylated vertebrate DNA, leaving bacterial DNA behind.
  - Host fraction was measured by qPCR before enrichment and by read mapping after.
  - Bias checks: allele dropout, inbreeding coefficient F and MDS, comparing blood and faeces from the same individual.
- **Main findings:**
  1. The host fraction before enrichment is low, especially in wild samples: mean 0.6% (range <0.01–4.9%), compared with 5.3% in captive samples.
  2. With the revised protocol (serial enrichment), the final all-wild library rose from a mean 0.3% host DNA to 28.8% of reads mapping, a mean 195-fold enrichment (range 23.7–486.9). An intermediate library reached 318-fold on average. Many of the samples were nearly a decade old.
  3. There is no significant enrichment bias. Unique-allele proportions were 2.3% in both blood and faeces (p = 0.97). Inbreeding coefficients F did not differ significantly (0.63 blood vs 0.71 faeces, p = 0.47). RAD-tag length, GC and CpG density were unchanged. Faeces and blood from the same animal sit together in MDS.
  4. After standard filtering, only 0.2% of SNPs associate with sample type, and none show significant missingness.
  5. The marginal cost is about US$2 per sample, roughly ten times cheaper than sequence capture (cf. snyder-mackler-2016-noninvasive at US$29–60 per sample). The method works with RADseq and other library preparations.
- **Caveats / notes:** FecalSeq does not enrich (hypomethylated) host mtDNA and may co-enrich nuclear DNA of other eukaryotes; small samples limit power for small effects. Wild samples could not be assigned to known individuals. Enrichment success varies widely and tracks the starting host fraction. Validation used RADseq, not whole-genome shotgun. The method was later used for Kafue genomics (chiou-2021-kafue) and for Mozambique faecal genomes (caldon-2025-mozambique).
- **Topics:** non-invasive genomics, faecal DNA, FecalSeq, MBD enrichment, CpG methylation, ddRADseq, Zambia, Kafue, Kinda, chacma, method
- **Source read:** full text (PMC, published version)
- **Summary written:** 2026-12-17
