# Boissinot et al. 2014: neutral nuclear variation and baboon demographic history

- **Citation:** [Boissinot et al., 2014](https://doi.org/10.1002/ajpa.22618). Neutral nuclear variation in baboons (genus Papio) provides insights into their evolutionary and demographic histories. *American Journal of Physical Anthropology* 155: 621–634.
- **DOI:** 10.1002/ajpa.22618
- **Species:** P. anubis, P. hamadryas, P. cynocephalus, P. papio, P. ursinus (Kinda not sampled). Outgroup: rhesus macaque.
- **Population / site:** 45 baboons. 35 come from the SNPRC colony (olive, yellow, hamadryas, Guinea); their origins were inferred from mtDNA ("Brown" region): the olive and yellow animals fall in the east olive–north yellow clade, so they are East African (Kenya/Tanzania). 10 wild chacma come from the Cape region of South Africa (south chacma mtDNA clade).
- **Sites:** `US-snprc`, `ZA-cape-peninsula`
- **Data:** 12 non-coding autosomal loci (~6.3 kb) plus 3 concatenated segments at Xq13.3 (~1.2 kb); 86 SNPs and 4 indels in ~7.5 kb. 18 polymorphic transposable-element insertions (12 L1, 6 Alu) found in the papAnu2 draft genome. L1 loci were chosen using a diagnostic 3′ mutation of the active baboon-specific L1 family.
- **Methods:** DnaSP diversity statistics, Tajima's D, multilocus HKA, FST/Dxy, STRUCTURE (best K = 5), NJ trees on distances and FST, *BEAST species tree, and G-PHoCS for Ne, divergence times and migration under two alternative northern topologies. Calibration used a human–baboon split at ~30 Ma (the per-year mutation rate in the PDF text is garbled; the paper calls it lower than the Old World monkey average) and a generation time of 8 years.
- **Main findings:**
  1. STRUCTURE's five clusters match the five morphotypes exactly. Most haplotypes are shared between at least two forms; only 7 of 90 polymorphisms are fixed in one form.
  2. Yellow baboons are the most diverse: 45 SNPs, π = 0.185 (autosomal loci). Guinea (π = 0.023) and chacma (π = 0.042) are the least diverse; olive is 0.140 and hamadryas 0.131.
  3. Autosomal FST between forms ranges from 0.277 to 0.889 and Dxy from 0.126% to 0.331%. Chacma is the most divergent.
  4. Tree: chacma is sister to all others; yellow is sister to an unresolved northern clade (olive, Guinea, hamadryas). The olive+hamadryas node has posterior 46%.
  5. G-PHoCS dates the root (chacma split) at 1.3–1.5 Ma, yellow vs north at 0.9–1.2 Ma, and the olive/Guinea/hamadryas split within the last 0.5 Ma (possibly 0.19 Ma).
  6. Ancestral Ne is about 37,000–73,000. Modern Ne: olive ~40,000, hamadryas ~31,000, yellow up to ~94,000, Guinea ~11,000, chacma ~7,000.
  7. Gene flow is highest between olive and yellow and is estimated to run mainly from olive into neighbouring forms; only olive→yellow has a 95% HPD excluding zero (Table 7).
- **Caveats / notes:**
  - Few loci. Most samples are captive animals of uncertain wild origin.
  - Chacma come from two Cape populations (South Africa), nearly monomorphic for mtDNA, and Kinda, northern chacma, southern yellow and western olive are missing. Our note (not the paper's): the chacma-basal topology may reflect which populations were sampled. The authors' own caveat is that ancient olive–yellow gene flow could distort the tree, and yellow's position needs southern samples. Whole-genome studies (rogers-2019-genomes, sorensen-2023-coancestry) instead find a north–south first split.
  - Transposable-element FST is biased upward for olive, because the insertions were found in an olive-derived genome.
- **Topics:** nuclear loci, multilocus coalescent, G-PHoCS, *BEAST, species tree, effective population size, divergence times, L1, Alu, SNPRC colony, captive samples
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
