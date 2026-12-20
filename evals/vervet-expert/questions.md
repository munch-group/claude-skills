# Evals: vervet-expert

> Status: knowledge (Q01–Q14), trigger (T13–T22) and boundary questions written.
> Run knowledge questions with `scripts/run-knowledge-evals.py` and trigger
> and boundary questions with `scripts/run-boundary-evals.py`.

Each question has a known answer so the skill can be checked with and
without it loaded. Three kinds:

- **knowledge**: the answer depends on content in the skill.
- **trigger**: a prompt that should load this skill.
- **boundary**: a prompt near a neighbouring skill. The known answer is the
  routing: which skills load. Boundary questions live in the file of the
  first skill they should load; all of them are indexed in
  `evals/BOUNDARIES.md`.

Formats are as in `evals/baboon-expert/questions.md`.

## Knowledge questions

## Q01: Which vervet taxon branches first
- Kind: knowledge
- Prompt: In genome-wide phylogenies of Chlorocebus, which taxon splits off first? Do the genome papers agree?
- Expected answer: Warren et al. 2015 and Svardal et al. 2017 put C. sabaeus first (then aethiops, tantalus, pygerythrus/cynosuros group); Seshadri et al. 2024 also sabaeus first. Pfeifer 2017 puts C. aethiops first (523–621 kya) with sabaeus+tantalus and cynosuros+pygerythrus as sister pairs. Svardal et al. attribute Pfeifer's topology to using fixed differences only. Must give both views.
- Should load: vervet-expert
- Source: warren-2015-genome (https://doi.org/10.1101/gr.192922.115); svardal-2017-hybridization (https://doi.org/10.1038/ng.3980); pfeifer-2017-demography (https://doi.org/10.1093/molbev/msx056)

## Q02: Tantalus ancestry in other taxa
- Kind: knowledge
- Prompt: Which vervet populations carry tantalus ancestry according to Svardal et al. 2017, and was the gene flow recent?
- Expected answer: Ghanaian sabaeus (D = 15.2%) and Kenyan/Tanzanian hilgerti (D = 5%). The gene flow was likely ancient rather than recent (MSMC, no long shared haplotypes); no evidence of current gene flow, though hybrid-zone sampling is needed.
- Should load: vervet-expert
- Source: svardal-2017-hybridization (https://doi.org/10.1038/ng.3980)

## Q03: Caribbean founding
- Kind: knowledge
- Prompt: Were the vervets of Barbados and St Kitts founded from the same source population?
- Expected answer: Probably not. Both are West African C. sabaeus, but Barbados is nearly as distinct from St Kitts/Nevis as from Gambian sabaeus, suggesting two independent founding events and bottlenecks (Svardal et al. 2017). Two different 17% figures are both correct: diversity is reduced by 28% and 17% relative to Gambia (by order of mention Barbados and St Kitts/Nevis, a reading the paper leaves implicit), and Nevis has 17% lower diversity than St Kitts and is a genetic subset of it, so was likely founded from St Kitts. St Kitts mtDNA groups with Senegal/Mauritania (Haus et al. 2013a); a useful extra, not essential.
- Should load: vervet-expert
- Source: svardal-2017-hybridization (https://doi.org/10.1038/ng.3980); haus-2013-mtdna (https://doi.org/10.1002/ajp.22113)

## Q04: Bale monkey introgression
- Kind: knowledge
- Prompt: Is there evidence of hybridisation in Bale monkeys, and does it affect both populations?
- Expected answer: Fragmented-forest (FF) Bale monkeys carry grivet/vervet mtDNA (clade C2) and share no haplotypes with continuous-forest (CF) animals (clade C5); genomes show ~9.5% grivet gene flow into FF and none detected into CF. C. djamdjamensis is sister to the grivet.
- Should load: vervet-expert
- Source: mekonnen-2018-bale (https://doi.org/10.1186/s12862-018-1217-y); seshadri-2024-bale (https://doi.org/10.3390/genes15111359)

## Q05: mtDNA clades vs species
- Kind: knowledge
- Prompt: How many mtDNA clades do African green monkeys have, and do they match species?
- Expected answer: Seven or nine clades (C1–C9; authors prefer nine). They follow geography, not species; every species except C. sabaeus is in more than one clade; discordance is near contact zones and attributed to introgression.
- Should load: vervet-expert
- Source: haus-2013-mtdna (https://doi.org/10.1002/ajp.22113)

## Q06: Y chromosome in East Africa
- Kind: knowledge
- Prompt: What does the Y chromosome show for vervets in southeast Ethiopia and Kenya/Tanzania?
- Expected answer: They share one Y haplotype although they belong to two distant mtDNA clades (C6 and C8); explained as ancient male-mediated introgression with nuclear swamping. Y variation overall is low (6 haplotypes).
- Should load: vervet-expert
- Source: haus-2013-ychrom (https://doi.org/10.1007/s10764-013-9717-5)

## Q07: Vervet Research Colony founders
- Kind: knowledge
- Prompt: How many founders did the Vervet Research Colony have, where did they come from, and how many colony members were sequenced?
- Expected answer: 57 wild-caught founders from St Kitts and Nevis (Caribbean C. sabaeus; colony founded at UCLA in the 1970s–80s); 725 colony members sequenced, 721 after QC (Huang et al. 2015). The ~500K association and ~150K linkage SNP panels are a useful extra, not essential.
- Should load: vervet-expert
- Source: huang-2015-721genomes (https://doi.org/10.1186/s12915-015-0152-2)

## Q08: Reference genome
- Kind: knowledge
- Prompt: What is the vervet reference genome, which animal is it from, and how many chromosomes does it have?
- Expected answer: Chlorocebus_sabaeus 1.1 (ChlSab1.1, GCA_000409795.2), 2.78 Gb, from VRC male 1994-021 (C. sabaeus of St Kitts origin); 29 autosomes (CAE1–29) plus X and Y; 2n = 60.
- Should load: vervet-expert
- Source: warren-2015-genome (https://doi.org/10.1101/gr.192922.115)

## Q09: SIV and host phylogeny
- Kind: knowledge
- Prompt: Did SIVagm co-diverge with its African green monkey hosts?
- Expected answer: The papers disagree. Wertheim and Worobey 2007: mitogenome and SIVagm trees are incongruent (SH tests), weakening codivergence; they propose host switching west to east. Svardal et al. 2017: SIVagm strains mirror host taxa, suggesting SIV was present before vervet divergence. Must give both.
- Should load: vervet-expert
- Source: wertheim-2007-mitogenomes (https://doi.org/10.1371/journal.ppat.0030095); svardal-2017-hybridization (https://doi.org/10.1038/ng.3980)

## Q10: Mutation rate used in vervet dating
- Kind: knowledge
- Prompt: What mutation rate and generation time do vervet genome papers use to date population splits?
- Expected answer: Warren et al. 2015 and Svardal et al. 2017: µ = 1.5 × 10⁻⁸ per bp per generation, 8.5-year generations. Pfeifer 2017 (demography): rhesus rate 5.9 × 10⁻⁹ with 8.5 years. The direct pedigree vervet rate (Pfeifer 2017, Evolution) is listed but not summarised.
- Should load: vervet-expert
- Source: warren-2015-genome; svardal-2017-hybridization; pfeifer-2017-demography

## Q11: Bergmann's rule in vervets
- Kind: knowledge
- Prompt: Does vervet body mass follow Bergmann's rule?
- Expected answer: In adult females yes (mass increases with latitude, not altitude); in males not overall, because C. sabaeus (St Kitts) males reach South African adult mass; without sabaeus males mass increases with latitude and altitude. Rensch's rule fails. (Turner et al. 2018.)
- Should load: vervet-expert
- Source: turner-2018-morphology (https://doi.org/10.1002/ajpa.23459)

## Q12: Samara life history
- Kind: knowledge
- Prompt: At what age do female vervets at Samara first conceive, and what fraction of infants survive to maturity?
- Expected answer: Observed mean 1370 days (3.7 y), median 1307 days (3.6 y); with censoring mean 4.2 y, median 4.5 y. Survival to maturity ~55% (bounds 0.45–0.65 in both sexes). The median female would not replace herself under study conditions.
- Should load: vervet-expert
- Source: henzi-2025-lifehistory (https://doi.org/10.1002/ajp.23527)

## Q13: Reproductive skew at Samara
- Kind: knowledge
- Prompt: How skewed is male reproduction in wild vervets, and does dominance predict mating success?
- Expected answer: At Samara, mating and paternity are only weakly skewed (mating B 0.023–0.030; paternity B 0.005–0.062, not consistently significant); mating success did not correlate with rank after α adjustment; paternity assigned for 94 of 97 infants with 21 STRs. (Minkner et al. 2018.)
- Should load: vervet-expert
- Source: minkner-2018-skew (https://doi.org/10.1093/jhered/esy048)

## Q14: Bijagós island green monkeys
- Kind: knowledge
- Prompt: Are the green monkeys on the Bijagós islands genetically at risk?
- Expected answer: They are differentiated from the mainland, have 4–10× higher F_ROH, fewer heterozygous sites and more homozygous derived (realised) load, with 8 fixed LoF genes incl. IFI16; but the authors conclude they are not yet at genetic risk; hunting and habitat loss are the immediate threats.
- Should load: vervet-expert
- Source: colmonero-2025-islands (https://doi.org/10.1111/mec.17815)

## Trigger questions

## T13: Vervet hybrid zones
- Kind: trigger
- Pair: trigger (vervet-expert)
- Prompt: Where do the different vervet monkey species hybridise, and what genetic evidence is there?
- Should load: vervet-expert (Match: all)
- May also load: admixture-introgression
- Should not load: baboon-expert
- Why: What is known about Chlorocebus populations.

## T14: Which data set to use
- Kind: trigger
- Pair: trigger (vervet-expert)
- Prompt: I want to scan African green monkey genomes for selection. Which published whole-genome data sets exist and how many animals do they have?
- Should load: vervet-expert (Match: all)
- May also load: none
- Should not load: baboon-expert
- Why: Which dataset to cite, Chlorocebus.

## T15: Grivet vs Bale monkey
- Kind: trigger
- Pair: trigger (vervet-expert)
- Prompt: How closely related are grivets and Bale monkeys?
- Should load: vervet-expert (Match: all)
- May also load: none
- Should not load: baboon-expert
- Why: Species names only, no genus name.

## T16: St Kitts origin
- Kind: trigger
- Pair: trigger (vervet-expert)
- Prompt: Where in Africa did the St Kitts monkeys come from?
- Should load: vervet-expert (Match: all)
- May also load: none
- Should not load: baboon-expert
- Why: Caribbean Chlorocebus, not named as such.

## T17: Paper lookup
- Kind: trigger
- Pair: trigger (vervet-expert)
- Prompt: What did Haus et al. 2013 find about the Y chromosome in Chlorocebus?
- Should load: vervet-expert (Match: all)
- May also load: none
- Should not load: none
- Why: What a specific Chlorocebus paper found.

## T18: Taxon names
- Kind: trigger
- Pair: trigger (vervet-expert)
- Prompt: Is Chlorocebus aethiops sabaeus the same as Chlorocebus sabaeus, and is hilgerti a vervet?
- Should load: vervet-expert (Match: all)
- May also load: none
- Should not load: none
- Why: How taxon names map.

## T19: Vero cells (negative)
- Kind: trigger
- Pair: trigger (negative)
- Prompt: What is the best protocol for passaging Vero cells for virus culture?
- Should load: none
- May also load: none
- Should not load: vervet-expert
- Why: Cell line, not the monkeys; description excludes Vero cells.

## T20: Macaque population genomics (negative)
- Kind: trigger
- Pair: trigger (negative)
- Prompt: What is known about population structure in rhesus macaques across China and India?
- Should load: none
- May also load: none
- Should not load: vervet-expert, baboon-expert
- Why: Different genus; no curated skill.

## T21: Baboon question (negative for vervet)
- Kind: trigger
- Pair: trigger (negative)
- Prompt: What is known about hybridisation between olive and yellow baboons at Amboseli?
- Should load: baboon-expert
- May also load: none
- Should not load: vervet-expert
- Why: Baboons; vervet-expert says use baboon-expert.

## T22: SIV pathogenesis (negative)
- Kind: trigger
- Pair: trigger (negative)
- Prompt: Why don't African green monkeys progress to AIDS when infected with SIV? Explain the immunology.
- Should load: none
- May also load: vervet-expert
- Should not load: none
- Why: Biomedical immunology is excluded, but the skill has relevant selection findings, so loading is acceptable.

## Boundary questions

## B50: Vervet introgression, what is known
- Kind: boundary
- Pair: admixture-introgression <-> vervet-expert
- Prompt: What have genomic studies found about gene flow between vervet species?
- Should load: vervet-expert (Match: all)
- May also load: none
- Should not load: admixture-introgression
- Why: What is known about vervets, not how to run a method.

## B52: Compare baboon and vervet hybridisation
- Kind: boundary
- Pair: baboon-expert <-> vervet-expert
- Prompt: Compare what is known about hybridisation in baboons and in vervets: are mtDNA and nuclear phylogenies discordant in both genera?
- Should load: baboon-expert, vervet-expert (Match: all)
- May also load: admixture-introgression
- Should not load: none
- Why: Asks about both genera.
