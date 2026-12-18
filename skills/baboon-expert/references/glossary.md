# Glossary: taxa, clade labels, terms and resources

Names as the summarised papers use them, and how they map onto each other.
Places (study sites, parks, sampling codes) are in the locality gazetteer
instead: use `scripts/geo.py find NAME` and
[localities.md](localities.md).

Where a mapping below is my own inference and no paper states it, it is
marked *(inferred)*.

## The six species

Most recent papers treat six phylogenetic species. Under the biological
species concept they are subspecies of one species, *Papio hamadryas*,
because they hybridise freely
([Fischer et al., 2019](https://doi.org/10.7554/eLife.50989);
[Gilbert et al., 2018](https://doi.org/10.1016/j.jhevol.2018.04.012),
whose authors disagree among themselves).

| Species | Common names | As a subspecies (older or colony papers) | Nuclear clade | Range ([Fischer et al., 2019](https://doi.org/10.7554/eLife.50989)) | Social system |
|---|---|---|---|---|---|
| *P. anubis* | olive, anubis | *P. hamadryas anubis* | North | N DR Congo and Kenya/Tanzania west to Sierra Leone, east to Eritrea | COKY |
| *P. hamadryas* | hamadryas | *P. h. hamadryas* | North | Eritrea, Ethiopia, Somalia, SW Arabia | Multilevel, male-philopatric |
| *P. papio* | Guinea | *P. h. papio* | North | Sierra Leone to Senegal and Mauritania | Multilevel, male-philopatric |
| *P. cynocephalus* | yellow | *P. h. cynocephalus* | South | East Africa | COKY |
| *P. ursinus* | chacma | *P. h. ursinus* | South | Southern Africa | COKY |
| *P. kindae* | Kinda | *P. cynocephalus kindae*, or lumped with yellow | South | Zambia, E Angola, S DR Congo | COKY |

North–south clades are from whole genomes
([Rogers et al., 2019](https://doi.org/10.1126/sciadv.aau6947);
[Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153)).
mtDNA does not follow species boundaries (see the clade labels below).

**Name traps:**

- "*Papio hamadryas*" in colony and older papers (e.g. the linkage maps of
  [Rogers et al., 2000](https://doi.org/10.1006/geno.2000.6245) and
  [Cox et al., 2006](https://doi.org/10.1016/j.ygeno.2006.03.020)) means
  baboons in general, here SNPRC colony animals (mostly olive and yellow
  and their crosses, per [Robinson et al., 2019](https://doi.org/10.1101/gr.247122.118)),
  not hamadryas baboons.
- "Savannah baboon" ([Storz et al., 2002a](https://doi.org/10.1093/oxfordjournals.molbev.a004022))
  is a non-specific name; that study population is Amboseli yellow.
- Older papers with five species have no Kinda: Kinda samples, if any,
  are counted as yellow ([Zinner et al., 2009a](https://doi.org/10.1371/journal.pone.0004859);
  [Martinez et al., 2019](https://doi.org/10.1016/j.jhevol.2019.01.007) shows that
  "yellow DRC" skulls are Kinda).
- Colony species labels are often wrong. In the SNPRC colony, "olive",
  "yellow" and "cross" records disagree with genomic ancestry for about
  10% of animals ([Robinson et al., 2019](https://doi.org/10.1101/gr.247122.118);
  [Kendall et al., 2024](https://doi.org/10.1371/journal.pone.0305157)).

## Subspecies, morphotypes and other names

| Name | Meaning in the papers | Source |
|---|---|---|
| grayfoot, grey-footed, grayfooted chacma; *P. u. griseipes* | Northern chacma (Zambia, Botswana, Zimbabwe, Mozambique, N South Africa). mtDNA clade B1, shared with southern yellow. | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209); [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038); [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207); [Jolly et al., 2011](https://doi.org/10.1002/ajp.20896) |
| Cape chacma; *P. u. ursinus* | Southern chacma. mtDNA clade A. | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209); [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207) |
| ruacana; *P. u. ruacana* | Chacma of Namibia and SW Angola. [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038) finds a Namibian subclade; [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) finds no support for a separate form. | [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038); [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209); [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) |
| *P. u. orientalis* / *occidentalis* | Tentatively matched to Keller's "eastern chacma" clade. | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) |
| *P. griseipes* (as a species) | Proposed if the ursinus and griseipes mtDNA lineages were ranked as species; the authors say nuclear data are needed to test this. | [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207) |
| *P. c. jubilaeus*, "dwarf chacma" | Keller matches it to the Luangwa yellow clade as *P. u. jubilaeus*; Martinez and [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) treat jubilaeus as a southern yellow form. The genus assignment differs between papers. | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209); [Martinez et al., 2019](https://doi.org/10.1016/j.jhevol.2019.01.007); [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) |
| *P. c. strepitus* | A southern yellow form. | [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) |
| *P. c. ibeanus*, "Ibean" | Northern yellow with northern mtDNA and wavier manes; Amboseli yellow baboons resemble it. | [Jolly, 2020](https://doi.org/10.1016/j.jhevol.2020.102819); [Alberts and Altmann, 2001](https://doi.org/10.1002/ajp.1); [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) |
| *P. a. tesselatum*, *P. a. heuglini* | Olive forms; mtDNA clade J matches them ([Grathwol et al., 2023](https://doi.org/10.7554/eLife.87513)). [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) uses tesselatum for central olive (DRC/Uganda) but heuglini for olive from Eritrea to northern Tanzania. | [Grathwol et al., 2023](https://doi.org/10.7554/eLife.87513); [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) |
| *P. doguera tibestianus* | Holotype from the Tibesti Mountains, Chad; possibly extinct Saharan relict; mtDNA clade K. | [Roos et al., 2021](https://doi.org/10.1002/ajpa.24186) |
| Gorongosa baboons | Central Mozambique; traditionally *P. u. griseipes*; mosaic of chacma and yellow traits. | [Martinez et al., 2019](https://doi.org/10.1016/j.jhevol.2019.01.007); [Santander et al., 2022](https://doi.org/10.1186/s12862-022-01999-7) |
| western yellow | Yellow baboons of western Tanzania (Mahale, Katavi) with Kinda, eastern yellow and southern olive ancestry. | [Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153) |
| allotaxon | Grubb's (1999) neutral term, applied to Papio by Jolly, for a parapatric, diagnosable baboon form, avoiding the species debate. | [Jolly, 2001](https://doi.org/10.1002/ajpa.10021) |
| COKY | Chacma, olive, Kinda and yellow: the male-dispersing, multi-male–multi-female species. | [Fischer et al., 2019](https://doi.org/10.7554/eLife.50989); [Jolly, 2020](https://doi.org/10.1016/j.jhevol.2020.102819) |

## Fossil and related taxa

| Taxon | Note | Source |
|---|---|---|
| *P. izodi* | Primitive; in cladistic analysis a stem member of the Papio–Lophocebus–Rungwecebus–Theropithecus clade, so maybe not true Papio. | [Gilbert et al., 2018](https://doi.org/10.1016/j.jhevol.2018.04.012) |
| *P. robinsoni* | South African Plio-Pleistocene; resembles anubis/hamadryas. | [Gilbert et al., 2018](https://doi.org/10.1016/j.jhevol.2018.04.012) |
| *P. (hamadryas) angusticeps* | Earliest modern Papio (~2.4–2.0 Ma, Malapa, Haasgat); resembles yellow/Kinda. | [Gilbert et al., 2018](https://doi.org/10.1016/j.jhevol.2018.04.012); [Jolly, 2020](https://doi.org/10.1016/j.jhevol.2020.102819) |
| *P. h. botswanae* | Fossil form reviewed by Gilbert. | [Gilbert et al., 2018](https://doi.org/10.1016/j.jhevol.2018.04.012) |
| *Theropithecus gelada* | Gelada; sister genus used as outgroup. Hybridises with Papio in captivity; shares Alu polymorphisms with Papio, most with Kinda. | [Jolly et al., 1997](https://doi.org/10.1023/A:1026367307470); [Walker et al., 2019](https://doi.org/10.1186/s13100-019-0187-y) |
| *Rungwecebus kipunji* | Kipunji, Tanzania. Rungwe population carries baboon mtDNA; Ndundulu population carries its own. Some Udzungwa yellow baboons carry kipunji mtDNA. | [Zinner et al., 2009a](https://doi.org/10.1371/journal.pone.0004859); [Burrell et al., 2009](https://doi.org/10.1016/j.ympev.2009.02.004); [Roberts et al., 2010](https://doi.org/10.1098/rsbl.2009.0741); [Zinner et al., 2018](https://doi.org/10.1098/rsbl.2017.0729) |
| *Lophocebus*, *Cercocebus*, *Mandrillus*, *Macaca* | Other papionins. Disotell et al. give genus relationships (Papio + Theropithecus; Cercocebus + Mandrillus); Liedigk et al. and Raaum et al. give genus-level dates. | [Disotell et al., 1992](https://doi.org/10.1093/oxfordjournals.molbev.a040700); [Liedigk et al., 2014](https://doi.org/10.1186/s12862-014-0176-1); [Raaum et al., 2005](https://doi.org/10.1016/j.jhevol.2004.11.007) |

## mtDNA clade labels

Different papers use different labels. The letters A–G come from
[Zinner et al., 2009b](https://doi.org/10.1186/1471-2148-9-83) and
[Zinner et al., 2013](https://doi.org/10.1002/ajpa.22185);
[Roos et al., 2021](https://doi.org/10.1002/ajpa.24186) added H, J and K,
and the review by [Kopp et al., 2023](https://doi.org/10.3390/genes14030614)
uses the full A–K set with subclades (B1, B2a, B2b, B3, G1–G4). Prefer
these letters.

| Letter | Lineage ([Kopp et al., 2023](https://doi.org/10.3390/genes14030614), [Roos et al., 2021](https://doi.org/10.1002/ajpa.24186)) | Other papers' labels |
|---|---|---|
| A | Southern (Cape) chacma; ND5 triplet deletion | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) "southern chacma"; [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038) clade 1 *(inferred: same region and a 3-bp indel)*; [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207) PU *(inferred)*; [Zinner et al., 2009a](https://doi.org/10.1371/journal.pone.0004859) "S1"; [Mathieson et al., 2020](https://doi.org/10.1093/gbe/evaa019) haplotype U13/U14 lies in it |
| B | Northern chacma + southern yellow | [Zinner et al., 2009b](https://doi.org/10.1186/1471-2148-9-83) haplogroup B |
| B1 | Northern / grayfoot chacma (eastern chacma is a subclade) | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) "northern chacma" and "eastern chacma"; [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038) clade 2; [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207) PG *(inferred)*; [Ferreira da Silva et al., 2026](https://doi.org/10.1007/s10329-026-01309-5) B1 (central Mozambique unit) |
| B2 (B2a, B2b) | Southern yellow, west and east of Lake Malawi | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) "southern yellow"; [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111) clades 4 and 5 *(inferred)* |
| B3 | Luangwa yellow | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) "Luangwa yellow"; [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111) clade 3 (Luangwa/W Malawi) *(inferred)* |
| C | Kinda | [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) "Kinda"; [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111) clade 2 |
| D | Olive west1 (Ivory Coast, W Nigeria; Aïr) | [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) haplogroup 4 *(inferred)* |
| E | Guinea (+ a Sierra Leone olive) | [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) haplogroup 6 *(inferred)* |
| F | Olive west2 (Nigeria, N Cameroon; Gashaka) | [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7) haplogroup 5 *(inferred)* |
| G | North-east: G1 northern yellow + eastern olive, G2 eastern olive, G3 hamadryas + local olive, G4 ([Kopp et al., 2023](https://doi.org/10.3390/genes14030614) suggests merging G2 into G3) | [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111) clade 9 (hamadryas + E/N olive + N yellow) *(inferred)*; [Grathwol et al., 2023](https://doi.org/10.7554/eLife.87513) G3-X, G3-Y, G3-Z subclades |
| H | Mahale Mountains, W Tanzania; deep, neither yellow nor Kinda | [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111) clade 1 *(inferred)* |
| J | Central olive (Gombe, DRC Kivu) | [Grathwol et al., 2023](https://doi.org/10.7554/eLife.87513) J (also Sudan east of the White Nile) |
| K | Olive west3 (Tibesti, Central African Republic) | [Roos et al., 2021](https://doi.org/10.1002/ajpa.24186) "west3"; [Kopp et al., 2023](https://doi.org/10.3390/genes14030614) suggests K may be the original olive clade |

Udzungwa yellow baboons with kipunji-type mtDNA sit outside all of these
([Roos et al., 2021](https://doi.org/10.1002/ajpa.24186);
[Zinner et al., 2018](https://doi.org/10.1098/rsbl.2017.0729)).

Hamadryas-specific schemes (no stated mapping between them):

- [Wildman et al., 2004](https://doi.org/10.1016/j.ympev.2003.12.014):
  clade I (Kenya/Tanzania olive and yellow) vs II (Ethiopia/Arabia), with
  IIA (Arabia south of 15°N), IIB (Arabia north of 15°N + Ethiopian
  hamadryas), IIC (Ethiopian hamadryas and all Ethiopian anubis).
- [Winney et al., 2004](https://doi.org/10.1111/j.1365-294X.2004.02288.x):
  clades 1 (Arabia only), 2 (Abha + Eritrean hamadryas and anubis = Hapke
  clade B), 3 (Eritrean hamadryas only = Hapke clade A).
- [Kopp et al., 2014a](https://doi.org/10.1016/j.jhevol.2014.08.003):
  clades X (Africa only), Y and Z, with Arabian subclades Arab_Y and
  Arab_Z.

[Zinner et al., 2015](https://doi.org/10.2982/028.104.0111) uses its own numbers 1–9 for East Africa, and [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7)
eight numbered haplogroups. Matches marked *(inferred)* rest on the
regions and taxa each paper gives for its clades. Within-chacma clusters: [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207) PU1–PU3 and
PG1–PG2.

## Social-system terms

| Term | Meaning | Source |
|---|---|---|
| OMU (one-male unit) | A leader male with females; the core unit in hamadryas (and "unit" in Guinea). | [Fischer et al., 2019](https://doi.org/10.7554/eLife.50989) |
| leader / follower male | Follower males attach to an OMU and may inherit its females; maternal kin of the leader more often than chance predicts (15 of 34 genotyped pairs were kin). | [Städele et al., 2016](https://doi.org/10.1002/ajp.22537) |
| clan, band, troop | Hamadryas levels above the OMU; at Filoha, neighbouring bands share sleeping cliffs. | [Fischer et al., 2019](https://doi.org/10.7554/eLife.50989); [Städele et al., 2015](https://doi.org/10.1016/j.jhevol.2014.10.019) |
| unit, party, gang, community | Guinea baboon levels. | [Fischer et al., 2019](https://doi.org/10.7554/eLife.50989); [Kopp et al., 2015](https://doi.org/10.1002/ajp.22415) |
| multi-male–multi-female group | The COKY social system: female philopatry, male natal dispersal. | [Fischer et al., 2019](https://doi.org/10.7554/eLife.50989) |
| philopatry | Staying in the natal group or area; male philopatry in hamadryas and Guinea. | [Jolly, 2020](https://doi.org/10.1016/j.jhevol.2020.102819) |
| consortship | Male mate-guarding of an oestrous female; in Amboseli, most copulations occur in consortships, and consortship time predicts paternity (Tung et al.). Galezo et al. use it as a measure of mating, with paternity assigned genetically. | [Tung et al., 2012](https://doi.org/10.1086/665993); [Galezo et al., 2022](https://doi.org/10.1016/j.cub.2022.01.082) |
| herding, abduction | Hamadryas males control females; abduction between units moves females ([Hammond et al., 2006](https://doi.org/10.1098/rspb.2005.3257)). At Awash, abduction had not been conclusively demonstrated ([Phillips-Conroy and Jolly, 1986](https://doi.org/10.1002/ajpa.1330710309)). | [Hammond et al., 2006](https://doi.org/10.1098/rspb.2005.3257); [Phillips-Conroy and Jolly, 1986](https://doi.org/10.1002/ajpa.1330710309) |

## Hybridisation terms

| Term | Meaning | Source |
|---|---|---|
| nuclear swamping | Immigrant males of one taxon breed into another over generations, so the population ends up with the immigrants' nuclear genome and phenotype but keeps its original mtDNA. Main explanation for mito–nuclear discordance in Papio. | [Zinner et al., 2009b](https://doi.org/10.1186/1471-2148-9-83); [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209); [Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153) |
| male hybrid index (MHI) | Nagel's score of external characters at Awash (originally eight; Phillips-Conroy and Jolly used seven, 0 (hamadryas) to 14 (anubis), rescaling group indices by 8/7). | [Phillips-Conroy and Jolly, 1986](https://doi.org/10.1002/ajpa.1330710309) |
| hybrid score (genetic) | Proportion of anubis ancestry from STRUCTURE on microsatellites (Amboseli). | [Tung et al., 2008](https://doi.org/10.1111/j.1365-294X.2008.03723.x) |
| recent vs historical hybrid | Amboseli: recent = an anubis-like immigrant ancestor within 7 generations; historical = admixed without one. | [Vilgalys et al., 2022](https://doi.org/10.1126/science.abm4917) |
| cryptic hybrid | Genetically admixed but yellow-looking animal. | [Tung et al., 2008](https://doi.org/10.1111/j.1365-294X.2008.03723.x) |
| F1, B1, B2, F2 | Colony cross classes (B = backcross). | [Ackermann et al., 2006](https://doi.org/10.1016/j.jhevol.2006.07.009); [Ackermann et al., 2014](https://doi.org/10.1016/j.jhevol.2014.05.004) |
| invasive anubis | Anubis expanding into neighbouring ranges by displacement and genetic infiltration (Jolly, 2001); at Amboseli, anubis males immigrate into yellow groups (Charpentier et al., 2008). | [Jolly, 2001](https://doi.org/10.1002/ajpa.10021); [Charpentier et al., 2008](https://doi.org/10.1111/j.1365-294X.2008.03724.x) |

## Genome assemblies and resources

| Name | What it is | Source |
|---|---|---|
| Panu_2.0 (UCSC name papAnu2) | Earlier olive draft assembly; used by several papers. Its LD map shows assembly-error "hotspots". | [Robinson et al., 2019](https://doi.org/10.1101/gr.247122.118); [Bergey et al., 2016](https://doi.org/10.1073/pnas.1525530113) |
| Panu_3.0 | Olive reference (animal 1X1155), chromosomes placed on rhesus; has large misassemblies. Used by [Rogers et al., 2019](https://doi.org/10.1126/sciadv.aau6947) and [Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153). | [Rogers et al., 2019](https://doi.org/10.1126/sciadv.aau6947); [Batra et al., 2020](https://doi.org/10.1093/gigascience/giaa134) |
| Panubis1.0 | Long-read + Hi-C olive assembly (animal 15944); chromosome numbering differs from Panu_3.0. Includes a partial Y. | [Batra et al., 2020](https://doi.org/10.1093/gigascience/giaa134) |
| Pcyn1.0 | Fragmented yellow assembly (SNPRC animal SWY). | [Wall et al., 2016](https://doi.org/10.1111/mec.13684) |
| Baboon Genome Analysis Consortium / diversity panel | 15 baboons + 1 gelada at ~30×. | [Rogers et al., 2019](https://doi.org/10.1126/sciadv.aau6947) |
| PRJNA433868 | SNPRC colony WGS BioProject (901 animals sequenced; 881 olive, yellow or cross analysed by Kendall et al.). | [Kendall et al., 2024](https://doi.org/10.1371/journal.pone.0305157); [Kos et al., 2021](https://doi.org/10.3389/fgene.2021.714282) |
| SNPRC (= SFBR, Southwest Foundation) | Southwest National Primate Research Center, San Antonio; pedigreed olive/yellow colony, founders from southern Kenya (Robinson et al.; Mercuri et al. say East Africa, often Kenya, possibly other countries). | [Robinson et al., 2019](https://doi.org/10.1101/gr.247122.118); [Mercuri et al., 2025](https://doi.org/10.1002/ajp.70096) |
| WaNPRC, WNPRC | Other US colonies supplying reference animals. | [Wall et al., 2016](https://doi.org/10.1111/mec.13684); [Vilgalys et al., 2022](https://doi.org/10.1126/science.abm4917) |
| ABRP, BABASE | Amboseli Baboon Research Project (since 1971) and its database. | [Alberts and Altmann, 2001](https://doi.org/10.1002/ajp.1); [Charpentier et al., 2008](https://doi.org/10.1111/j.1365-294X.2008.03724.x) |
| FecalSeq | Methylation-based host-DNA enrichment of faecal DNA. | [Chiou and Bergey, 2018](https://doi.org/10.1038/s41598-018-20427-9) |
| LCLAE | Local ancestry from low-coverage genotype likelihoods (named in Vilgalys et al.; the precursor method is in Wall et al., 2016). | [Wall et al., 2016](https://doi.org/10.1111/mec.13684); [Vilgalys et al., 2022](https://doi.org/10.1126/science.abm4917) |
| TYpeSTeR | Y-STR genotyping pipeline for short reads. | [Mutti et al., 2023](https://doi.org/10.1038/s41598-023-40931-x) |

Full citations and DOIs for every source named above are in
[papers.md](papers.md).
