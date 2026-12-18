# Spot-check of summaries, 2026-12-18

Three independent sub-agents checked 21 summaries against the full texts
and supplements in `private/` (18 drawn at random with
`random.seed(20261218)`, plus rogers-2019-genomes, sorensen-2023-coancestry
and vilgalys-2022-selection because the overview relies on them most).
They also checked every sentence in `references/overview.md` and
`references/glossary.md` that cites these papers. Each flagged item was
then re-checked against the paper text before fixing. (Agent reports with
short quotes stay outside the repo.)

## Result

| Summary | Verdict | Fixed |
|---|---|---|
| ackermann-2014-phenotype | 1 error | Rotated teeth were in an F1 male and an unknown-pedigree hybrid, not the B1 female; added female MANOVA result and zygomatic-suture null |
| alberts-2001-amboseli | 1 error | Immigrants: 5 of 19 (not 5 of 14) anubis/hybrid males came young; noted the paper's inconsistent 35.7%; five traits in juveniles |
| bergey-2016-dopamine | 1 error | Second pathway enriched at all widths is inflammation (chemokine/cytokine), not hypoxia/HIF; project name marked as background; exome ranking hedged |
| jolly-1997-intergeneric | 2 errors + omission | McDade's classes (intermediate, extreme, parental); the cladistic test recovered the correct tree; added the P1-0 result, ecological selection and the Bole Valley estimate |
| sithaldeen-2009-chacma | 1 minor error | Map ID 15 attributed to Newman et al. 2004 (per Table 1) |
| zinner-2013-mitogenomes | 1 error | Sites line said no localities; Table 1 has 10 georeferenced sites, now in the gazetteer; pages added; noted the apparently swapped A/B labels for De Hoop and Blyde River |
| fogel-2021-affiliation | minor | "likely independent" |
| kendall-2024-colony-ancestry | minor | Hedged yellow-founder olive segments; Tractor percentage attributed to the full workflow |
| kopp-2014-social-mtdna | minor | Pages; 777 includes GenBank; HapStar networks (not median-joining); hd 0.978 vs Table I 0.987 |
| kopp-2023-review | minor | Added Papio–Theropithecus Alu introgression |
| robinson-2019-colony | minor | Pages; olive and yellow founders both show ROH |
| rogers-2000-linkage | minor | "Most complex" softened to the paper's wording |
| rogers-2019-genomes | minor | PacBio animal; wild sites (Mikumi, Awash, Kafue) added to text and gazetteer; PSMC statement limited to five species |
| snyder-mackler-2016-noninvasive | minor | Sample framing; olive-baboon baits; enrichment by capture; cost assumptions; GC-bias wording |
| sorensen-2023-coancestry | minor | Dendro Park chacma site added, so the Sites line now gives 19 localities |
| stadele-2016-hamadryas-kin | minor | Conclusion stated as the authors' suggestion |
| szmulewicz-1999-awash-alu | minor | HWE for the six groups only; distribution data attributed to Cole et al. 1997 |
| vilgalys-2022-selection | minor | Aberdares not an unadmixed reference; SNPRC anubis founders are |
| walker-2017-alu-species | minor | Pages; olive loci not exclusive; Chunga hedged |
| ferreira-da-silva-2018-guinea | minor | GB sample sizes; reanalysis of existing data |
| kopp-2015-guinea-dispersal | clean | Added whole-population IBD |

Overall: 6 of 21 summaries had factual errors (7 errors in all), 14 had only
minor issues, 1 was clean. Numbers were almost always reproduced exactly;
the errors were misattributions (which animal, which pathway, which
source), one wrong denominator and one wrong methods description.

Synthesis fixes: overview (Bergey ancestry claim, Städele "often" →
"more often than chance", Kalahari timing, Walker's 494-locus attribution);
glossary (leader–follower kin, PRJNA433868 901 vs 881, clade letters A–G vs
A–K, G1 includes eastern olive).

Not applied (optional detail): Ferreira da Silva 2018 26-km results and
GB66 counts; Rogers 2000 Nadeau–Taylor estimates; Sithaldeen 2009 root date
and Holocene contact; Rogers 2019 order of dating approaches; Bergey
Tables S1–S2 (not available).

Implication for the other 66 summaries: about a quarter may hold one
misattribution-type error. Worth a second pass if the skill is to be
shared widely.

## Second pass: the other 66 summaries

Eight more independent checkers covered the remaining 66 summaries with
the same brief (8–9 papers each, balanced by text length). Every flagged
quote was confirmed in the paper text before fixing.

Result: 2 factual errors, both in descriptive fields
(boissinot-2014-nuclear said chacma came from one population, not two
Cape populations; burrell-2009-kipunji said no field localities, but
Table 1 gives seven, now in the gazetteer). Four more items were
unsupported statements: an invented "78%" in cox-2006-linkage; "small
testes" listed as a hamadryas-only trait in jolly-2020-philopatry;
fischer-2019-review site list naming sites the review never mentions;
a cross-reference to Rogers 2019 presented as Jordan 2018's own claim.
Clean: 13 summaries. The other 51 had minor issues: dropped hedges
("suggests", "likely", "weakly"), wrong denominators or sample framing,
missing secondary results, and incomplete citations (11 now have pages
or article numbers). Every number in the main findings matched.

Synthesis fixes: overview (Boissinot is 12 autosomal loci, not 15, and the
chacma-first explanation was ours; Elton agrees rather than contrasts;
colony "persist past F1" split by paper; Steely founders vs descendants;
Städele "only weakly"; Lawson Handley low Y variation is low male Ne, not
gene flow; Santander Y dates hedged). Glossary: 13 rows (allotaxon is
Grubb's term; Nagel's MHI had eight characters; abduction at Awash
undemonstrated; consortship vs paternity; heuglini not clade J per Zinner
2011; P. izodi stem P/L/R/T; Disotell gives no dates; LCLAE naming; SNPRC
origin; griseipes species proposal; colony name trap; invasive anubis).

Not applied: Roos 2021 and Mathieson 2020 volume/pages (not in the texts),
Chamafumba GMA (no coordinates in the gazetteer), and optional extra
results listed in the reports (e.g. Jolly 2001 "Seedeaters" analogy,
Gilbert 2018 sample counts, Cox 2006 PHA17 coverage).

Across all 87: 9 factual errors in 8 summaries, about 4 unsupported
statements, and many hedging and completeness issues, all fixed.
