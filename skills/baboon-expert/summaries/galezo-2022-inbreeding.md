# Galezo et al. 2022: how Amboseli baboons avoid inbreeding

- **Citation:** [Galezo et al., 2022](https://doi.org/10.1016/j.cub.2022.01.082). Mechanisms of inbreeding avoidance in a wild primate. *Current Biology* 32: 1607–1615.
- **DOI:** 10.1016/j.cub.2022.01.082
- **Species:** P. cynocephalus with anubis admixture (Amboseli).
- **Population / site:** Amboseli, Kenya, using census, behaviour and pedigree data from 1971 to 2019.
  - Wild-feeding groups.
  - The semi-provisioned "Lodge group", which fed partly at a tourist-lodge refuse pit and was monitored 1984–1997. Its members were 50% heavier and their male dispersal was reduced.
- **Sites:** `KE-amboseli`
- **Data:**
  - Pedigree: 1,624 individuals with known mothers and 652 with known fathers. Maternal lineages go up to 9 generations deep. Paternity was assigned with microsatellites (Cervus); no extra-group paternity has ever been found.
  - Mating: consortships during each female's 5-day fertile window. Main model: 1,700 windows of 178 adult females, with 208 males.
- **Methods:**
  - Co-residence analysis of opposite-sex kin pairs: what separated them (death, dispersal or group fission) and for how long they lived together.
  - Bayesian logistic regression (rstanarm) of consortship occurrence by kin class, natal status, rank, age and group composition, with random effects for male and female identity.
  - Three models: main, adolescent subfertility (first 9 cycles), and Lodge vs wild-feeding.
  - Robustness check adding genome-wide ancestry (LCLAE from ~1× WGS), available for 182 of 386 animals.
- **Main findings:**
  1. Demography separates most kin. Most opposite-sex adult kin never co-reside: 90% of mother–son pairs, 81% of father–daughter pairs and 86% of half-siblings.
     - Death before adulthood separates 56–61% of pairs, and 74–79% of mother–son pairs, because sons mature later (~7.5 vs ~4.5 years).
     - Male dispersal separates 40–54% of pairs in which both members survive.
     - Of 282 kin pairs that did co-reside, 76% did so for less than a year.
  2. When kin co-reside, mate choice avoids inbreeding for r ≥ 0.25. Relative to unrelated pairs, the odds of a consortship are 97.7% lower for mother–son, 83.8% lower for father–daughter, 96.2% lower for maternal half-siblings and 73.2% lower for paternal half-siblings. Maternal kin therefore avoid each other more than paternal kin with the same r, pointing to limits on recognising paternal kin.
  3. Natal males are half as likely to consort as immigrants. There is no clear avoidance between half-aunt/uncle–nephew/niece (r = 0.125) or half-first cousins.
  4. Adolescent subfertile females are ~70% less likely to consort. Paternal siblings consort about twice as often during the female's adolescence, but father–daughter avoidance is not relaxed.
  5. Inbred offspring are rare: 6 of 607 (1%) in wild-feeding groups. In the Lodge group the rate is 4 of 45 (9%), about 10 times higher (χ² = 17.3, p = 0.003); all four were sired by one male with his paternal half-sisters. Kin avoidance in mating was not relaxed in the Lodge group; its excess comes from more and longer co-residence of kin with reduced male dispersal. The authors say provisioned groups are potentially at greater risk, but this rests on one group and few inbred individuals.
- **Caveats / notes:**
  - Undetected kin make the estimates conservative.
  - Inbred-offspring counts are minimums, because only genotyped offspring are counted.
  - The Lodge sample is small.
  - Inbreeding depression is documented in captive baboons; see robinson-2019-colony for colony-level inbreeding.
- **Topics:** Amboseli, inbreeding avoidance, kin recognition, paternal kin, dispersal, consortship, mate choice, pedigree, provisioning, anthropogenic disturbance, reproductive biology
- **Source read:** full text (PMC, likely author manuscript)
- **Summary written:** 2026-12-17
