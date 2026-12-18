# Elton and Dunn 2020: baboon biogeography, skull form and body-mass evolution

- **Citation:** [Elton and Dunn, 2020](https://doi.org/10.1016/j.jhevol.2020.102799). Baboon biogeography, divergence, and evolution: morphological and paleoecological perspectives. *Journal of Human Evolution* 145: 102799.
- **DOI:** 10.1016/j.jhevol.2020.102799
- **Species:** All Papio species in a papionin and cercopithecid context; fossil Papio and other papionins discussed.
- **Population / site:** Continent-wide. The diet–skull analysis links museum skulls to 10 field diet sites (Mt Assirik, Erer-Gota, Comoé, Gombe, Masai Mara, Chololo, Gilgil, Amboseli, Mikumi, Giant's Castle); specimen coordinates are given in Table 4.
- **Sites:** 26 further sites outside named areas — 26 sampling sites in all: `scripts/geo.py paper elton-2020-biogeography`
- **Data:**
  - Modern papionin ranges (IUCN) coded into 6 African regions (after Brummitt) plus Arabia (7 areas); time tree from TimeTree.
  - 45 provenanced, masculinized skulls (geometric morphometric data from Dunn et al. 2013) matched to diet composition, environment (temperature, seasonality, NDVI, altitude), geography and mtDNA phylogeny (Zinner et al. 2009).
  - Body masses for 111 male and 110 female cercopithecids; fossil Papio masses estimated from M2 length.
- **Methods:** BioGeoBEARS model choice (DEC best) for ancestral ranges; two-block partial least squares (PLS) between skull shape (raw and size-controlled) and each factor block; BayesTraits ancestral body mass and variable-rates (reversible-jump) models.
- **Main findings:**
  1. Ancestral range of Papio: West, Northeast, East and South Tropical Africa; southern clade ancestor in South Tropical Africa (not the far south), northern clade in West, Northeast and East Tropical Africa. This conflicts with a fossil record that is South African only until well into the Pleistocene.
  2. The authors propose a South Tropical origin, rapid spread south and west (perhaps in waves: P. angusticeps-like, then P. robinsoni-like northern-clade animals), and slower movement north-east, possibly because large colobines and Theropithecus oswaldi densely occupied eastern African niches ("high-density blocking") until their extinction, perhaps partly due to Homo.
  3. Skull shape correlates most with diet (RV 0.33; 0.22 size-controlled): long-faced robust skulls with subterranean foods, short-faced gracile ones with fruit, also within P. anubis and without chacmas. Shape also correlates with geography (0.31), phylogeny (0.20) and environment (0.21); environment and diet are strongly linked (0.63).
  4. Estimated ancestral body mass: papionin male 10.9 kg, female 6.7 kg; Papio male 21.6 kg, female 12.4 kg. Large size in P. anubis and P. ursinus evolved convergently, and large size in Papio, Theropithecus and Mandrillus independently.
  5. Variable-rate models are strongly favoured for males (log Bayes factor 44.5; accelerated rates in Papio, Theropithecus, Mandrillus and some macaque clades), less clearly for females (10.8). Male mean masses vary about 12 kg across Papio species vs about 5 kg in females, so size divergence is probably driven more by sexual selection than environment.
- **Caveats / notes:**
  - Diet analysis rests on 45 skulls linked to diet studies from other times and places.
  - Range reconstruction uses coarse regions and only modern ranges; adding fossils simply returns the fossil regions.
  - Body-mass models ignore within-species variation.
  - Related: gilbert-2018-fossils (fossil Papio), sithaldeen-2009-chacma (chacma origin), zinner-2015-eastafrica (northern–southern boundary), martinez-2019-gorongosa (same skull database), rogers-2019-genomes (body masses, admixture).
- **Topics:** biogeography, ancestral range, BioGeoBEARS, papionins, fossils, Pleistocene, skull morphology, geometric morphometrics, diet, underground storage organs, body mass, sexual selection, Theropithecus, competition, chacma baboon, olive baboon
- **Source read:** full text (published version, PDF supplied)
- **Summary written:** 2026-12-18
