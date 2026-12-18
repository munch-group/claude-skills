# Wall et al. 2016: low-coverage genomes reveal old, intermittent anubis admixture in Amboseli

- **Citation:** [Wall et al., 2016](https://doi.org/10.1111/mec.13684). Genomewide ancestry and divergence patterns from low-coverage sequencing data reveal a complex history of admixture in wild baboons. *Molecular Ecology* 25: 3469–3483.
- **DOI:** 10.1111/mec.13684
- **Species:** P. cynocephalus × P. anubis.
- **Population / site:**
  - Amboseli, Kenya: 23 animals. Ten were putatively unadmixed yellow, nine known hybrids and three unknown (all low coverage); plus HAP at high coverage, also putatively unadmixed.
  - Reference: 13 unadmixed anubis (6 WaNPRC captive, probably from Darajani/Kibwezi founders; 7 Maasai Mara) and 9 Mikumi yellow (Tanzania).
  - SNPRC yellow (SWY) and anubis (SWA) high-coverage genomes.
- **Sites:** `KE-amboseli`, `KE-darajani`, `KE-masai-mara`, `TZ-mikumi`, `US-snprc`, `US-wanprc`
- **Data:**
  - New yellow baboon assembly **Pcyn1.0** from SNPRC animal SWY: SOAPdenovo, ~47× coverage, 3.09 Gb. Scaffold N50 887 kb (vs 529 kb for Panu2.0); contig N50 28.9 kb.
  - HAP at ~19.6×; ~2× for the other 44 animals.
  - ~2.1 M ancestry-informative SNPs (yellow–anubis frequency difference ≥0.2) in the first 200 kb of 3,742 scaffolds.
- **Methods:**
  - New composite-likelihood local-ancestry method using genotype likelihoods. This is the forerunner of LCLAE (used in vilgalys-2022-selection). Simulations show near-perfect calls for tracts ≥100 kb.
  - FST (Hudson) between high-coverage genomes and ancestry-tract length analyses.
  - S/(S+F) (shared polymorphisms vs fixed differences) in 2,817 windows, compared with isolation–migration and island-model simulations.
- **Main findings:**
  1. Diversity π: 0.206% (anubis SWA), 0.210% (SNPRC yellow SWY), 0.251% (Amboseli HAP).
     - Yellow–anubis FST: 0.23 (HAP vs SWA) and 0.33 (SWY vs SWA). Enough differentiation for low-coverage local ancestry.
  2. Genomic ancestry agrees with pedigree/life-history expectations (r² = 0.899) and morphology scores (r² = 0.724).
  3. Even "unadmixed" Amboseli yellow baboons carry 12–26% anubis ancestry, mostly in heterozygous tracts.
     - HAP is 19% anubis: 67.6% pure yellow, 26.1% mixed, 6.3% pure anubis. His ancestors predate the 1982 immigration wave.
     - FST checks confirm the tract calls, and heterozygosity is elevated in mixed tracts.
  4. Ancestry tracts are short:
     - The two halves of each 200-kb window disagree in 17–31% of regions per individual (mean agreement 77.6%).
     - Mean tract length is 233–421 kb on scaffolds >4 Mb.
     - This fits admixture hundreds of generations ago.
  5. S/(S+F) has the expected mean (0.369) but far greater variance than isolation–migration or equilibrium island models (0.100 vs 0.043/0.049). Secondary-contact models can fit; the interpretation is intermittent contact repeated many times.
  6. Interpretation:
     - The 1980s hybridisation wave is one episode in a recurrent process.
     - The narrow hybrid zone coexists with gene flow despite no known hybrid fitness costs and no clear barriers.
     - This rejects a purely recent-contact (recent anubis range expansion) explanation.
     - The non-Amboseli SNPRC pair (SWY vs SWA) shows a similar signal, so historical gene flow is not confined to Amboseli.
     - The data support an origin of the "ibean" yellow morphotype through ancient anubis × yellow admixture.
- **Caveats / notes:**
  - The fragmented assembly and lack of a genetic map prevent dating tracts in generations. Later done with DATES (vilgalys-2022-selection: ~283 generations) using the map in wall-2022-recombination.
  - Small sample. Coverage figures in the PDF text extraction are partly garbled (read here as ~47×, ~19.6× and ~2×).
  - The SNPRC yellow reference SWY was later shown to be part of an admixed founder pool (vilgalys-2022-selection: ~17% anubis in the "yellow" SNPRC founders).
- **Topics:** hybridisation, admixture, local ancestry, low-coverage sequencing, Amboseli, yellow baboon genome assembly, Pcyn1.0, secondary contact, isolation-with-migration, FST, ancestry tracts
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
