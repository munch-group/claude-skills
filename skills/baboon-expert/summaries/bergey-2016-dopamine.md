# Bergey et al. 2016: dopamine pathway differentiation between hamadryas and anubis baboons (Awash)

- **Citation:** [Bergey et al., 2016](https://doi.org/10.1073/pnas.1525530113). Dopamine pathway is highly diverged in primate species that differ markedly in social behavior. *Proceedings of the National Academy of Sciences USA* 113: 6178–6181.
- **DOI:** 10.1073/pnas.1525530113
- **Species:** P. hamadryas and P. anubis (and hybrids) from the Awash hybrid zone.
- **Population / site:** Awash National Park, Ethiopia (given as 8.86° N, 40.06° E); wild animals trapped, blood-sampled and released 1984–1998. The paper does not name the project; background: the Awash National Park Baboon Research Project of Phillips-Conroy and Jolly.
- **Sites:** `ET-awash`
- **Data:**
  - ddRADseq (SphI + MluCI) of 232 animals; 212 kept; 45,643 SNPs after missingness filters, 32,410 after LD pruning; mapped to the draft anubis genome papAnu2. SRA PRJNA315895.
  - Unadmixed animals by ADMIXTURE (K = 2, ancestry > 0.999): 114 anubis and 23 hamadryas used for FST.
  - Exomes (Roche SeqCap human kit) of 8 animals: 2 anubis, 2 hamadryas, 4 hybrids.
- **Methods:** Per-SNP Weir–Cockerham FST between species, smoothed around genes with a Gaussian kernel (σ = 50, 100, 150 kb) using rhesus macaque annotations (two assemblies); bootstrap P values per gene; PANTHER pathway enrichment (Mann–Whitney, about 160–164 pathways; no multiple-testing correction, described as exploratory); SnpEff high-impact and loss-of-function variant enrichment in the exomes.
- **Main findings:**
  1. Of the pathways tested, two were enriched for high differentiation at all three smoothing widths: the dopamine receptor-mediated signalling pathway (enrichment P 0.016–0.033) and inflammation mediated by chemokine and cytokine signalling (P 0.029–0.043). Hypoxia response via HIF (σ = 100–150 kb), Wnt signalling (50 kb) and DNA replication (150 kb) were enriched at some widths (Table 1).
  2. Within the dopamine pathway, three genes are in the top 10% of differentiated regions at all widths: SLC6A3 (dopamine transporter, DAT1; FST 0.46–0.65), COMT (0.36–0.46) and PPP1CC (0.53–0.66). Most other pathway genes are not outliers, suggesting change across many components.
  3. In the exomes, the dopamine pathway ranks second among the pathways with significantly more high-impact or loss-of-function variants than expected (the main text does not say which list; Tables S1–S2 not read).
  4. Interpretation: inherited dopamine differences may underlie species-typical male behaviour (hamadryas males are more impulsive and start herding juvenile females early), matching earlier findings of different dopamine metabolite (HVA) levels in cerebrospinal fluid of the two species and their hybrids. PPP1CC also matters for male reproduction, relevant to the species' different sperm competition and testis size.
- **Caveats / notes:**
  - Functional and behavioural genetics; Kasper's scope excludes functional research, so this is kept mainly as an Awash population-genomic dataset (RADseq of 212 animals with ancestry estimates).
  - Exploratory: no correction for multiple tests, reduced-representation data, annotations lifted from macaque; one "loss-of-function" PPP1CC variant was heterozygous in all animals, likely an annotation or duplication artefact.
  - Only 23 unadmixed hamadryas.
  - Awash background: phillips-conroy-1986-awash, szmulewicz-1999-awash-alu; testis differences: jolly-2003-testis.
- **Topics:** Awash, hamadryas, anubis, hybrid zone, ddRADseq, FST outliers, adaptive divergence, dopamine, SLC6A3, DAT1, COMT, PPP1CC, social behaviour, impulsivity, exome, ADMIXTURE, Ethiopia
- **Source read:** full text (published version, PDF supplied)
- **Summary written:** 2026-12-18
