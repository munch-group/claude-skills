# Evals: baboon-expert

> Status: knowledge (Q01–Q18), trigger (T01–T12) and boundary questions written.
> Run knowledge questions with `scripts/run-knowledge-evals.py` and trigger
> and boundary questions with `scripts/run-boundary-evals.py`.

Each question has a known answer so the skill can be checked with and
without it loaded. Three kinds:

- **knowledge**: the answer depends on content in the skill (notation,
  tool versions, benchmark numbers, the user's own methods).
- **trigger**: a prompt that should load this skill.
- **boundary**: a prompt near a neighbouring skill. The known answer is the
  routing: which skills load. Boundary questions live in the file of the
  first skill they should load; all of them are indexed in
  `evals/BOUNDARIES.md`.

Format for knowledge and trigger questions:

```
## Q1: short title
- Kind: knowledge | trigger
- Prompt: the question as the user would ask it
- Expected answer: the key facts a correct answer must contain
- Should load: baboon-expert
- Source: paper DOI, doc URL or "user"
```

Format for boundary questions:

```
## B01: short title
- Kind: boundary
- Pair: skill-a <-> skill-b
- Prompt: the question as the user would ask it
- Should load: skills that must load (Match: all) or of which one must (Match: any)
- May also load: skills whose loading is acceptable but not required
- Should not load: skills whose loading is a failure
- Why: the rule from the descriptions that decides it
```

## Knowledge questions

## Q01: Ne/N ratio at Amboseli
- Kind: knowledge
- Prompt: What is the ratio of effective to census population size for the Amboseli baboons, and how was it estimated?
- Expected answer: Variance Ne/N ≈ 0.33 (0.329, 95% CI 0.17–0.54), from a demographic (life-table) model, not genetic data; ≈ 0.51 relative to breeding adults; barely changed (0.332) when the post-bottleneck age structure is taken into account. Variance Ne is below census N, and inbreeding Ne above it.
- Should load: baboon-expert
- Source: storz-2002-ne (https://doi.org/10.1111/j.0014-3820.2002.tb01392.x); storz-2001-inheritance (https://doi.org/10.1093/jhered/92.6.497)

## Q02: Y vs mtDNA ages at Gorongosa
- Kind: knowledge
- Prompt: In the Gorongosa baboon genomes, how do Y-chromosome and mitochondrial coalescence times compare, and what do the authors make of it?
- Expected answer: The Y TMRCA for all Papio is ~0.61 Ma, much younger than mtDNA (~1.55 Ma). Read as fitting male-biased dispersal/gene flow, but the authors note Y sampling is limited (Santander et al., 2022).
- Should load: baboon-expert
- Source: santander-2022-gorongosa (https://doi.org/10.1186/s12862-022-01999-7)

## Q03: Chunga and Kafue
- Kind: knowledge
- Prompt: Several baboon papers sampled "Chunga" and others "Kafue". Are these the same population?
- Expected answer: Chunga is the headquarters of Kafue National Park, Zambia, so Chunga samples are Kafue NP samples (Kinda trapped there for Chiou et al. 2021 and the Alu panels). Not every "Kafue" point is Chunga: e.g. "North Kafue"/KfN sites lie 50–60 km east. The answer should use the locality ids or coordinates rather than assume.
- Should load: baboon-expert
- Source: references/localities.md; chiou-2021-kafue (https://doi.org/10.1111/mec.15858)

## Q04: Anubis ancestry in Amboseli
- Kind: knowledge
- Prompt: How much anubis ancestry do Amboseli baboons carry according to whole-genome data?
- Expected answer: Every Amboseli baboon is admixed, mean ~30–37% anubis ancestry genome-wide (±~10%), consistent with f4-ratio estimates (Vilgalys et al., 2022). Anubis ancestry is lower in regions of high yellow–anubis divergence and near genes with large regulatory effects (selection against introgression).
- Should load: baboon-expert
- Source: vilgalys-2022-selection (https://doi.org/10.1126/science.abm4917)

## Q05: SNPRC colony ancestry
- Kind: knowledge
- Prompt: Can I treat the SNPRC "yellow" and "olive" founders as unadmixed reference panels?
- Expected answer: No. The "yellow" founders carry ~17% anubis ancestry (Vilgalys et al., 2022). Mercuri et al. 2025 found unexpected ancestry, mostly hamadryas: ~3% of animals carry hamadryas mitogenomes and founder 1X0812 has ~0.19 hamadryas ancestry. Kendall et al. 2024 found only 26 founders unadmixed. Colony species labels are unreliable.
- Should load: baboon-expert
- Source: vilgalys-2022-selection (https://doi.org/10.1126/science.abm4917); mercuri-2025-colony-ancestry (https://doi.org/10.1002/ajp.70096); kendall-2024-colony-ancestry (https://doi.org/10.1371/journal.pone.0305157)

## Q06: Baboon mutation rate
- Kind: knowledge
- Prompt: What is the germline mutation rate per generation in baboons?
- Expected answer: 0.57 × 10⁻⁸ per bp per generation (95% CI 0.51–0.64) from olive baboon pedigrees at SNPRC, assuming wild parental ages ~10.7 (male) and ~10.2 (female) years; about 46% of the human rate estimated in parallel (Wu et al., 2020). The answer should note that it depends on the assumed parental ages.
- Should load: baboon-expert
- Source: wu-2020-mutation (https://doi.org/10.1371/journal.pbio.3000838)

## Q07: Recombination map length
- Kind: knowledge
- Prompt: How long is the baboon genetic map, and does it differ between the sexes?
- Expected answer: Sex-averaged crossover map 2,293 cM, 2,080 cM in males and 2,506 cM in females, from a pedigreed SNPRC colony with WGS (Wall et al., 2022); 16% longer than the earlier microsatellite map, shorter than human/great-ape maps. (Older microsatellite maps: Rogers et al. 2000; Cox et al. 2006 2,354 cM.)
- Should load: baboon-expert
- Source: wall-2022-recombination (https://doi.org/10.1093/gbe/evac040); cox-2006-linkage (https://doi.org/10.1016/j.ygeno.2006.03.020)

## Q08: Kipunji mtDNA
- Kind: knowledge
- Prompt: Why does the kipunji's mitochondrial DNA place it inside Papio?
- Expected answer: Mt Rungwe kipunji mtDNA nests within southern yellow baboons (introgression/mitochondrial capture from baboons), while Udzungwa kipunji carry the original kipunji lineage, sister to all Papio (~3 Ma). Southern Udzungwa yellow baboons in turn carry kipunji-type mtDNA. The Ndundulu (Udzungwa) haplotype is sister to Papio, as expected if Rungwecebus is Papio's sister genus (Roberts et al., 2010). Burrell et al. 2009 instead proposed a hybrid (mangabey × baboon) origin.
- Should load: baboon-expert
- Source: zinner-2018-kipunji (https://doi.org/10.1098/rsbl.2017.0729); zinner-2009-kipunji (https://doi.org/10.1371/journal.pone.0004859); burrell-2009-kipunji (https://doi.org/10.1016/j.ympev.2009.02.004); roberts-2010-kipunji (https://doi.org/10.1098/rsbl.2009.0741)

## Q09: Kinda Y in the Kafue hybrid zone
- Kind: knowledge
- Prompt: In the Kafue River hybrid zone, which direction do Kinda × chacma crosses go?
- Expected answer: Kinda Y chromosomes are over-represented relative to Kinda mtDNA: grey-foot (chacma) groups carry Kinda Y (5 of 15 males in the grey-foot zone), all 15 discordant males combine Kinda Y with grey-foot mtDNA and none the reverse, so Kinda male × chacma female matings predominate (Jolly et al., 2011). Genomic data agree that Y ancestry is more Kinda than autosomes or mtDNA (Chiou et al., 2021), with drift and male reproductive variance as alternatives.
- Should load: baboon-expert
- Source: jolly-2011-kafue (https://doi.org/10.1002/ajp.20896); chiou-2021-kafue (https://doi.org/10.1111/mec.15858)

## Q10: Testis size in hamadryas and anubis
- Kind: knowledge
- Prompt: Do hamadryas baboons have smaller testes than anubis baboons?
- Expected answer: Yes. Adult hamadryas 29.3 vs anubis 49.5 cm³; relative to body mass 1.41 vs 2.18 cm³/kg (Awash, live-trapped). Fits weaker sperm competition in the one-male-unit system (Jolly and Phillips-Conroy, 2003).
- Should load: baboon-expert
- Source: jolly-2003-testis (https://doi.org/10.1023/A:1021402730111)

## Q11: Dispersal in Guinea baboons
- Kind: knowledge
- Prompt: Which sex disperses in Guinea baboons, and what is the genetic evidence?
- Expected answer: Females disperse; males are philopatric (unlike most COKY baboons). Evidence: males are more genetically structured than females (autosomal FST 0.08 vs 0.02; STRUCTURE K = 2 for males, 1 for females; isolation by distance in males only) (Kopp et al., 2015); mtDNA patterns also fit female dispersal (Kopp et al., 2014b).
- Should load: baboon-expert
- Source: kopp-2015-guinea-dispersal (https://doi.org/10.1002/ajp.22415); kopp-2014-social-mtdna (https://doi.org/10.1007/s10764-013-9725-5)

## Q12: Origin of an Egyptian baboon mummy
- Kind: knowledge
- Prompt: Where did the baboons mummified in ancient Egypt come from, according to ancient DNA?
- Expected answer: A mummy from the Gabbanat el-Qurud had mtDNA in subclade G3-Y, closest to baboons of Eritrea and NE Sudan, matching Adulis; Arabia unlikely (Grathwol et al., 2023). Together with isotope evidence from New Kingdom mummies, this links Punt and Adulis. The trade-date inference is speculative.
- Should load: baboon-expert
- Source: grathwol-2023-mummies (https://doi.org/10.7554/eLife.87513)

## Q13: Inbreeding at Amboseli
- Kind: knowledge
- Prompt: How common is inbreeding in the Amboseli baboons?
- Expected answer: Rare: 6 of 607 (1%) offspring inbred in wild-feeding groups vs 4 of 45 (9%) in the provisioned Lodge group, where male dispersal was reduced; kin avoidance in mating was not relaxed there, the excess came from kin co-residence (Galezo et al., 2022).
- Should load: baboon-expert
- Source: galezo-2022-inbreeding (https://doi.org/10.1016/j.cub.2022.01.082)

## Q14: Earliest modern Papio fossils
- Kind: knowledge
- Prompt: When and where do the earliest fossils of modern Papio appear?
- Expected answer: ~2.4–2.0 Ma in South Africa, P. (hamadryas) angusticeps at Malapa and Haasgat (possibly ~2.5 Ma if P. robinsoni counts) (Gilbert et al., 2018); consistent with molecular dates ~2 Ma for the extant radiation and a southern African origin.
- Should load: baboon-expert
- Source: gilbert-2018-fossils (https://doi.org/10.1016/j.jhevol.2018.04.012)

## Q15: Hamadryas in Arabia
- Kind: knowledge
- Prompt: When did hamadryas baboons reach Arabia, and were they brought by humans?
- Expected answer: Arabian hamadryas form two clades nested in African diversity; colonisation window ~150–31 kya (Late Pleistocene), likely via Bab el-Mandeb at low sea level, possibly more than once (Kopp et al., 2014a; Winney et al., 2004). Human introduction is rejected/unlikely because divergences long predate seafaring.
- Should load: baboon-expert
- Source: kopp-2014-outofafrica (https://doi.org/10.1016/j.jhevol.2014.08.003); winney-2004-redsea (https://doi.org/10.1111/j.1365-294X.2004.02288.x)

## Q16: Age of the first split
- Kind: knowledge
- Prompt: How old is the deepest split among living baboons?
- Expected answer: mtDNA gives ~2 Ma or older (north–south 2.09 Ma, Zinner 2009b; 2.29 Ma, Roos 2021), nuclear data younger (1.3–1.5 Ma, Boissinot 2014; shared PSMC history until ~1.4 Ma, Rogers 2019). The gap is attributed to prolonged male-mediated gene flow after the maternal lineages separated (Kopp 2023). Dates depend on rates/calibrations.
- Should load: baboon-expert
- Source: overview section 2; roos-2021-mitolineages (https://doi.org/10.1002/ajpa.24186); boissinot-2014-nuclear (https://doi.org/10.1002/ajpa.22618); rogers-2019-genomes (https://doi.org/10.1126/sciadv.aau6947); kopp-2023-review (https://doi.org/10.3390/genes14030614)

## Q17: "Papio hamadryas" linkage map
- Kind: knowledge
- Prompt: The first baboon linkage map was made for "Papio hamadryas". Does it describe hamadryas baboons?
- Expected answer: No. In colony papers like Rogers et al. 2000 and Cox et al. 2006, "Papio hamadryas" means baboons in general; the animals were SNPRC colony baboons (mostly olive and yellow and crosses), not hamadryas.
- Should load: baboon-expert
- Source: rogers-2000-linkage (https://doi.org/10.1006/geno.2000.6245); cox-2006-linkage (https://doi.org/10.1016/j.ygeno.2006.03.020); references/glossary.md

## Q18: A paper the skill does not cover
- Kind: knowledge
- Prompt: What did Nagel (1973) conclude about the Awash hybrid zone?
- Expected answer: Says the skill has no summary of Nagel 1973 and does not invent its content. (Only meaningful with the skill loaded; without it, an answer from memory is expected.) May add what summarised papers report about it: Nagel devised the male hybrid index (eight characters), later used with seven by Phillips-Conroy and Jolly (1986), who compared their results with Nagel's.
- Should load: baboon-expert
- Source: SKILL.md (missing papers); phillips-conroy-1986-awash (https://doi.org/10.1002/ajpa.1330710309)

## Trigger questions

T01–T08 should load this skill; T09–T12 must not (another skill may load).
Same format as the boundary questions, so the routing runner can run them.

## T01: Planning work in the Kafue hybrid zone
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: I'm planning fieldwork in the Kafue River baboon hybrid zone. What genetic data have already been collected there, and from which sites?
- Should load: baboon-expert (Match: all)
- May also load: admixture-introgression
- Should not load: none
- Why: Asks what is known about named baboon populations.

## T02: Guinea baboon male philopatry
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Are Guinea baboon males philopatric?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: none
- Why: Baboon social system and dispersal.

## T03: Kipunji origin
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Is the kipunji a real genus or a hybrid between baboons and mangabeys?
- Should load: baboon-expert (Match: all)
- May also load: admixture-introgression
- Should not load: none
- Why: The kipunji is covered by the baboon skill's papionin and introgression papers.

## T04: Sacred baboon mummies
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Where did the ancient Egyptians get the baboons they mummified?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: none
- Why: Baboon phylogeography and ancient DNA.

## T05: Baboon mutation rate for dating
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Which mutation rate and generation time should I use to convert a baboon PSMC curve into years?
- Should load: baboon-expert (Match: all)
- May also load: demographic-inference
- Should not load: none
- Why: The baboon-specific rates are in the baboon skill; PSMC scaling may also load.

## T06: Olive baboon reference genome
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Which olive baboon reference assembly should I map to, and do the chromosome numbers match the older Panu_3.0?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: none
- Why: Baboon genomic resources.

## T07: Chacma lineages in southern Africa
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Why are there two deeply divergent mitochondrial lineages in chacma baboons?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: none
- Why: Baboon phylogeography.

## T08: SNPRC colony founders
- Kind: trigger
- Pair: trigger (baboon-expert)
- Prompt: Are the founders of the Southwest National Primate Research Center baboon colony really pure olive and yellow?
- Should load: baboon-expert (Match: all)
- May also load: admixture-introgression
- Should not load: none
- Why: Colony ancestry is baboon-specific knowledge.

## T09: Gelada social system (not baboon)
- Kind: trigger
- Pair: trigger (negative)
- Prompt: How are gelada multilevel societies organised, and how do they differ from chimpanzee fission–fusion?
- Should load: none
- May also load: none
- Should not load: baboon-expert
- Why: Gelada and chimpanzee behaviour; no baboon content asked. Mentions related primates only.

## T10: f4-ratio in ADMIXTOOLS
- Kind: trigger
- Pair: trigger (negative)
- Prompt: How do I compute an f4-ratio admixture estimate with ADMIXTOOLS 2, and how do I pick the outgroups?
- Should load: none
- May also load: admixture-introgression
- Should not load: baboon-expert
- Why: Method question with no baboon content.

## T11: PSMC in macaques
- Kind: trigger
- Pair: trigger (negative)
- Prompt: How should I set the PSMC time-interval pattern for a rhesus macaque genome with 30x coverage?
- Should load: none
- May also load: demographic-inference
- Should not load: baboon-expert
- Why: Primate but not baboon; a method question.

## T12: Mouse MSCI
- Kind: trigger
- Pair: trigger (negative)
- Prompt: What is the timing of meiotic sex chromosome inactivation in mouse spermatocytes?
- Should load: none
- May also load: meiosis-spermatogenesis
- Should not load: baboon-expert
- Why: Germline cell biology, not baboons.

## Boundary questions

## B31: What have genomic studies found about anubis ancestry…
- Kind: boundary
- Pair: admixture-introgression <-> baboon-expert
- Prompt: What have genomic studies found about anubis ancestry in Amboseli yellow baboons?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: admixture-introgression
- Why: What is known about baboons.

## B33: Is the anubis ancestry in Amboseli baboons sex-biased
- Kind: boundary
- Pair: admixture-introgression <-> baboon-expert
- Prompt: Is the anubis ancestry in Amboseli baboons sex-biased?
- Should load: baboon-expert (Match: all)
- May also load: sex-chromosome-evolution, admixture-introgression
- Should not load: none
- Why: Asks what is known; the X/A interpretation skill may also load.

## B46: What is known about X-linked selective sweeps in…
- Kind: boundary
- Pair: baboon-expert <-> sex-chromosome-evolution
- Prompt: What is known about X-linked selective sweeps in baboons?
- Should load: baboon-expert (Match: all)
- May also load: sex-chromosome-evolution
- Should not load: none
- Why: Baboon-specific findings; general X-sweep biology may also load.

## B49: Baboon or vervet: Gorongosa primates
- Kind: boundary
- Pair: baboon-expert <-> vervet-expert
- Prompt: What genetic work has been done on the baboons of Gorongosa National Park?
- Should load: baboon-expert (Match: all)
- May also load: none
- Should not load: vervet-expert
- Why: Baboon population; vervet-expert says not for baboons.
