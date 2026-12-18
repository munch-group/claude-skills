# Zinner et al. 2009: range-wide mtDNA phylogeography of Papio and the case for introgressive hybridisation

- **Citation:** [Zinner et al., 2009](https://doi.org/10.1186/1471-2148-9-83). Mitochondrial phylogeography of baboons (*Papio* spp.): indication for introgressive hybridization? *BMC Evolutionary Biology* 9: 83.
- **DOI:** 10.1186/1471-2148-9-83
- **Species:** All Papio taxa (chacma, Kinda, yellow, olive, hamadryas, Guinea); gelada and other primates as outgroups/calibrations.
- **Population / site:** 67 specimens (64 faecal, 2 museum, 1 from a wildlife centre) from 53 sites across Africa and Yemen.
- **Sites:** range-wide, 54 localities in 21 countries (Angola, Botswana, Cameroon, Côte d'Ivoire, DR Congo, Eritrea, Ethiopia, Guinea, Kenya, Malawi, Mozambique, Namibia, Nigeria, Senegal, Somalia, South Africa, Tanzania, Uganda, Yemen, Zambia, Zimbabwe) — `scripts/geo.py paper zinner-2009-phylogeography`
- **Data:** mtDNA "Brown region" (896 bp) + complete cytb (1,140 bp), concatenated 2,036 bp: 54 haplotypes.
- **Methods:** Bayesian and ML trees. BEAST dating on 2,023 bp with three calibrations (Homo–Pan, Pongo–African apes, Macaca–Papio). The authors give 27 primate individuals in the text and 18 Papio individuals in the Fig. 4 legend.
- **Main findings:**
  1. mtDNA clades follow geography, not species. Of the five then-recognised species, only Guinea baboons are monophyletic; the others are mitochondrially para- or polyphyletic. Kinda (then lumped with yellow) form their own clade, which the authors take as support for P. kindae.
  2. Seven major haplogroups (A–G) in a southern and a northern clade (each weakly supported, so the split was rapid):
     - A: southern chacma (Cape, Drakensberg, western RSA, S/W Namibia, SW Angola). Has an ND5 triplet deletion, a unique autapomorphy.
     - B: northern chacma (Mozambique, N RSA, Zimbabwe, Botswana, S-central Zambia, NE Namibia) **mixed with southern yellow** (Malawi, E Zambia, SE Tanzania).
     - C: Kinda (central Zambia).
     - Northern clade, west: olive west1 (D; Ivory Coast, W Nigeria), olive west2 (F; central/E Nigeria, N Cameroon) and Guinea (E).
     - Northern clade, east (G): mixed coastal yellow (Kenya), central olive (W Uganda/E DRC), N yellow + E olive (Kenya, N Tanzania, Somalia), and NE olive + hamadryas (Ethiopia, Eritrea, Arabia).
     - Ten terminal haplogroups; southern yellow is paraphyletic.
  3. Dating (mya, 95% CI):

     | Split | Date |
     |---|---|
     | Theropithecus–Papio | 3.99 (2.92–5.09) |
     | Papio north–south | **2.09 (1.54–2.71)** |
     | Northern east–west | 1.89 |
     | Southern chacma split | 1.80 |
     | n chacma + s yellow vs Kinda (N6) | 1.49 |
     | n chacma vs s yellow | 0.94 |
     | Guinea vs olive w2 | 1.36 |
     | Coastal yellow (start of the East African radiation) | 0.68 |
     | NE olive + hamadryas vs E olive + n yellow | 0.32 |

     Deep (~2 Ma) divergences exist within yellow, olive and chacma; East African species diverged recently (<0.7 Ma).
  4. Interpretation:
     - The geographic coherence of the discordance argues for introgressive hybridisation over incomplete lineage sorting.
     - Mechanism: male-mediated introgression and nuclear swamping (males disperse, females are philopatric), so swamped populations leave only their mtDNA.
     - Scenario: a southern African origin ~2.1 Ma, then dispersal north via savannah corridors during arid phases. Repeated isolation in forest-expansion phases and reconnection with hybridisation.
     - Similar to other savannah mammals (hartebeest, giraffe, lion, etc.). Fits Jolly's "north–south split" and "philopatry at the frontier" ideas.
- **Caveats / notes:**
  - mtDNA only; ILS is not formally excluded. The calibration set and models are of their time; later mitogenome dating (zinner-2013-mitogenomes) and nuclear genomes (rogers-2019-genomes) revise the details.
  - Small inconsistency: the text attributes the 1.49 Ma node (N6) to "Kinda diverged", whereas Table 1 labels N6 "n chacma + s yellow/Kinda".
  - Foundational for: keller-2010-southern, zinner-2011-voyagers, zinner-2013-mitogenomes, sithaldeen-2015-aridification, kopp-2014-social-mtdna and the faecal-sample sampling strategy of the Zinner/Roos group.
- **Topics:** mtDNA, phylogeography, paraphyly, introgressive hybridisation, nuclear swamping, divergence dating, Brown region, cytochrome b, Pleistocene climate, savannah corridors, southern African origin, all Papio species
- **Source read:** full text (published version; OA)
- **Summary written:** 2026-12-17
