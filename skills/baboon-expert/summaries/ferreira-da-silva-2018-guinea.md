# Ferreira da Silva et al. 2018: disrupted sex-biased dispersal in Guinea baboons

- **Citation:** [Ferreira da Silva et al., 2018](https://doi.org/10.1371/journal.pone.0194189). Disrupted dispersal and its genetic consequences: comparing protected and threatened baboon populations (Papio papio) in West Africa. *PLoS ONE* 13: e0194189.
- **DOI:** 10.1371/journal.pone.0194189
- **Species:** P. papio.
- **Population / site:**
  - Guinea-Bissau (GB): fragmented, hunted, human-dominated landscape. Sites are Cantanhez Woodlands NP (peninsula), Cufada Lagoons NP (~50 km from Cantanhez) and Boé NP (~100–120 km away); 165 km maximum extent.
  - Senegal (SEN): continuous population in Niokolo-Koba NP. Sites are Gue Damantan, Simenti, Camp Lion, Lingue Kountou and Niokolo.
  - The two populations are ~150 km apart and form distinct genetic clusters.
- **Sites:** `GW-boe`, `GW-cantanhez`, `GW-cufada`, `SN-niokolo-koba` (5 sites) — 5 sampling sites in all: `scripts/geo.py paper ferreira-da-silva-2018-guinea`
- **Data:** Reanalysis of existing faecal microsatellite data: 13 autosomal loci, with molecular sexing. GB: 143 unique genotypes (54 males, 89 females; Cantanhez 71, Cufada 51, Boé 21). SEN 66-km set: 165 genotypes (97 males, 68 females) before removing a cluster of 7 similar animals. Genotype quality index (QI) averaged 0.87 (GB) and 0.86 (SEN); allelic dropout 14–16%.
- **Methods:** STRUCTURE by sex, sex-specific spatial autocorrelation (GenAlEx), GENECLASS first-generation migrant detection, and corrected assignment indices (mAIc, vAIc). Analyses were run at three scales: 165 km in GB, 66 km comparing GB with SEN, and 26 km within protected areas.
- **Main findings:**
  1. At 165 km in GB, males and females do not differ in STRUCTURE clustering (K = 2), and females are more similar than males at large distances. Both point to female-mediated gene flow at a large scale, consistent with earlier mtDNA results.
  2. Cufada is a contact zone where genetically differentiated males meet. 41% of males there are admixed, and two first-generation migrant males came from Boé. Cufada males have negative mAIc (−1.16) and females positive (0.54), suggesting male-mediated gene flow in southern GB.
  3. At 66 km, Senegal shows female-biased dispersal: males are more structured, and the sex-specific autocorrelation patterns differ (p = 0.0001).
  4. At the same scale in coastal GB (Cantanhez–Cufada), there is no detectable sex bias (STRUCTURE K = 1; sexes do not differ, p = 0.30). GB females are more related within neighbouring groups than SEN females, suggesting modest or recent restriction of female dispersal.
  5. The authors attribute the GB pattern to behavioural responses to hunting and fragmentation (low group density, little home-range overlap). They argue that disrupted dispersal is an overlooked genetic cost of human disturbance.
- **Caveats / notes:**
  - Microsatellites only. Faecal samples cannot always be assigned to individuals or groups.
  - GB has a female-skewed sample in the coastal sites and SEN a male-skewed one.
  - Some loci deviate from HWE in SEN because of substructure.
  - For background on Guinea baboon female-biased dispersal, see kopp-2015-guinea-dispersal and fischer-2019-review.
- **Topics:** Guinea baboon, sex-biased dispersal, female dispersal, anthropogenic fragmentation, hunting, conservation genetics, microsatellites, faecal DNA, spatial autocorrelation, Guinea-Bissau, Senegal, Niokolo-Koba
- **Source read:** full text (PMC, published version)
- **Summary written:** 2026-12-17
