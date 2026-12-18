# Baboon study localities: names, coordinates, distances

A gazetteer of every place the summarised papers sample or name, so that
different names for one place can be recognised and distances between
populations computed instead of guessed.

## Files

- `localities.tsv`: one row per locality.
  - **area**: a park, field site, region or colony, e.g. `ZM-kafue` or `KE-amboseli`.
  - **site**: a sampling point inside an area (`ZM-kafue.chunga`) or outside any named area (`TZ.segera`). The parent area is in `parent`.
  - Columns: `aliases` (other names and paper codes), `taxa` (as sampled), `papers` (slugs of summaries that mention it), `precision`, `coord_source`, `note`.
- `locality-mentions.tsv`: one row per paper × place, with the code and name **as written in that paper**, the coordinates it gives, the sample size, and the locality it links to (`km_from_locality` = how far the paper's own coordinate is from the canonical one).
- `../scripts/geo.py`: lookups and great-circle distances. Python standard library only.
- Every summary has a `Sites:` line with the locality ids it uses.

## Answering questions

Always run the script; do not estimate distances from memory.

```
python3 scripts/geo.py find Chunga          # what is this place, which ids?
python3 scripts/geo.py show ZM-kafue         # record, its sites, and every paper's name/code for them
python3 scripts/geo.py paper chiou-2021-kafue
python3 scripts/geo.py dist TZ-ndundulu TZ-rungwe          # 346 km
python3 scripts/geo.py dist ID1 ID2 ID3 ...                # matrix
python3 scripts/geo.py near TZ-mikumi --n 10               # nearest wild localities
python3 scripts/geo.py near ZM-kafue.chunga --km 50
python3 scripts/geo.py within -15.9 25.9 25                 # around a point
```

- **Same population under different names?** `show` the area. If two papers' names or codes resolve to the same site, or to sites in the same area, it is the same sampled population. Sites less than 1 km apart are merged into one site. Report the distance anyway when it matters.
- **State the precision with every distance.**
  - `point`: a sampling coordinate from a paper's table.
  - `minute`: degree-minute coordinates, about 2 km.
  - `area`: a gazetteer point for a whole park.
  - `centroid`: the mean of an area's sampled sites.
  - `approx`/`degree`: rounded values, tens of kilometres to about 100 km.
  - A distance between two `area` points is only as good as the parks are small. Kafue NP is about 240 km long; Kruger NP is about 350 km long.
- **Captive colonies** (`US-snprc`, `US-wanprc`, `ET-addis`) are not wild populations. `near` and `within` skip them unless `--captive` is given. Where a colony's founders came from is in the note: SNPRC founders came from southern Kenya, around `KE-darajani` and `KE-kibwezi`, near Amboseli.
- **Checks against the papers:**
  - [Kopp et al., 2015](https://doi.org/10.1002/ajp.22415) give 3, 6, 23 and 62 km from Simenti to Gué Damantan, Camp du Lion, Lingue Kountou and Niokolo. `geo.py` gives 3.4, 6.5, 23.3 and 62.4 km.
  - [Roberts et al., 2010](https://doi.org/10.1098/rsbl.2009.0741) put the two kipunji populations 350 km apart. `geo.py` gives 346 km.

## Where the coordinates come from

1. **Sample tables.** These come from the papers and their open-access supplements:
   - [Zinner et al., 2009](https://doi.org/10.1186/1471-2148-9-83): Additional file 1.
   - [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7): Table 7.1.
   - [Keller et al., 2010](https://doi.org/10.1002/ajpa.21209): Table 1.
   - [Kopp et al., 2014](https://doi.org/10.1007/s10764-013-9725-5): Table S1.
   - [Kopp et al., 2014](https://doi.org/10.1016/j.jhevol.2014.08.003): Table 1.
   - [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111): Appendix 2.
   - [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207): S2 Table.
   - [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038): Table 1 (degrees, minutes, seconds; samples sharing a coordinate are one row, coded by their map numbers).
   - [Elton and Dunn, 2020](https://doi.org/10.1016/j.jhevol.2020.102799): Table 4, provenances of museum skulls to 0.1°, stored as `approx`.
   - [Chiou et al., 2021](https://doi.org/10.1111/mec.15858): Table 1.
   - [Roberts et al., 2010](https://doi.org/10.1098/rsbl.2009.0741): Table 1.
   - [Wildman et al., 2004](https://doi.org/10.1016/j.ympev.2003.12.014): Table 1.
   - A few coordinates given in running text, e.g. Mikumi in [Rogers and Kidd, 1996](https://doi.org/10.1002/(SICI)1098-2345(1996)38:2<157::AID-AJP4>3.0.CO;2-Y), Awash in [Bergey et al., 2016](https://doi.org/10.1073/pnas.1525530113), and Gorongosa and Catapú in [Ferreira da Silva et al., 2026](https://doi.org/10.1007/s10329-026-01309-5).

   Values are as published, except for fixing PDF-extraction artefacts such as minus signs.
2. **Areas.** Coordinates come from Wikidata, with the item id in `coord_source`. A few come from OpenStreetMap or from hand-checked overrides. Any area point more than 40 km from all of its sites is flagged. If it is more than 80 km from all of them, the centroid of the sites is used instead.
3. **Papers without coordinates.** Places such as Amboseli, the SNPRC colony or the [Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153) localities are linked by name to an area.

The build scripts and their inputs are in `curation/baboon-expert/` and are not packaged with the skill. Rebuild with `build_sites.py`, then `build_localities.py`, then `add_site_lines.py`. `sites/qc_report.md` lists everything the automatic checks flagged.

## Name traps

- **Segera.**
  - `KE-laikipia`: Segera Ranch in Laikipia, Kenya. Olive baboons; codes Seg, SegT, SegK.
  - `TZ.segera`: a different place in Tanzania. Yellow baboons; code Sgr in [Zinner et al., 2015](https://doi.org/10.2982/028.104.0111).
  - Within Kenya, "Segera Ranch" also has two coordinates 83 km apart: SegT 36.016°E and SegK 36.758°E.
- **Kibale.** Zinner 2011's Kib1 and Kib2 are the sites that Kopp 2014 and Zinner 2015 call Kb2 and Kb1. The codes are swapped. Use the site ids.
- **Managasha.** "Man" is 8.968°N in Zinner 2009 and Kopp 2014, but 9.083°N in Zinner 2011, where Kopp uses Mng. The two points are 13 km apart, and both are in `ET-managasha`.
- **Arborobo = Mt. Abagamsei.** Same code (Aba) and the same coordinates in Kopp 2014 Table S1 and Kopp 2014 J Hum Evol. **Seronera River** (Kopp) is the same site as Serengeti "Nir" (Zinner 2011).
- **Dada (Bolo), Assab area (Eritrea).** One code (Dad) has three different coordinates, up to 17 km apart, in Kopp 2014 S1, Kopp 2014 JHE and Zinner 2015.
- **"Lower Zambezi (Bridge Camp)"** (Zinner 2015) and Keller's Bridge Camp and Great East sites are at the Luangwa bridge on the Great East Road. They are about 125 km from Lower Zambezi NP and are kept as separate sites.
- **Kafue.**
  - Chunga is the park headquarters. It is where Kinda were trapped for [Chiou et al., 2021](https://doi.org/10.1111/mec.15858) and the Alu panels of Walker 2017 and [Steely et al., 2017](https://doi.org/10.1093/gbe/evx184).
  - "North Kafue (Tar road)" and KfN (Zinner/Keller) are different points, 50–60 km east of Chunga.
  - Ngoma, Musa, Nanzhila and Dendro Park are the southern, mixed part of the hybrid zone.
- **Awash.**
  - Wildman 2004's "Awash" is two points: 8°54′N 39°55′E and the coarser 9°N 40°E.
  - Awash Station (ASt) and Awash Falls (AFa) are separate sites, linked to `ET-awash`.
  - Filoha, the hamadryas site, is in the north of the park but has no published coordinates. Use `ET-awash` as a proxy and say so.
- **Ndundulu vs Udzungwa.** The Ndundulu kipunji population ([Roberts et al., 2010](https://doi.org/10.1098/rsbl.2009.0741)) is in the Udzungwa Mountains but outside the national park. The Udzungwa NP yellow baboons with kipunji-like mtDNA are in [Zinner et al., 2018](https://doi.org/10.1098/rsbl.2017.0729). The two are 19 km apart.
- **Elton and Dunn 2020 diet sites are not skull sites.** Each skull is linked to the diet data of a field site, but the skull itself can be far from it. The "Giant's Castle" chacma skulls come from the Karoo (31–32°S, 23–24.5°E), not KwaZulu-Natal. The "Comoé" olive skulls come from Togo and Ghana, not Comoé NP in Côte d'Ivoire. They are stored under their own coordinates as `museum skull, <taxon> (<lat> <lon>)`, with the diet site in the note.
- **Catapú–Gorongosa distance.** Papers give about 120–150 km (Martinez 2019, Caldon 2025, Ferreira da Silva 2026), probably measured from the park's northern edge. The Catapú reference point is about 210 km from Ferreira da Silva's Gorongosa point and 237 km from Chitengo (`MZ-gorongosa`).
- **Charpentier 2012 transect.** Its 15 southern-Kenya localities (Bissil, Emali, Kiboko, Kibwezi, Magadi, Namanga, Oloitoktok, Sultan Hamud, Taveta and others) are linked by name to town-level areas. Their sample coordinates are only in Supplementary Table S1, which has not been seen.
- **Colony names.** SNPRC = SFBR = SFRE (Southwest Foundation) = Texas Biomedical Research Institute, all `US-snprc`. WaNPRC = WNPRC, `US-wanprc`.

## Coordinate problems found (handled in `corrections.tsv`)

- **Bindura** (Zimbabwe), [Kopp et al., 2014](https://doi.org/10.1007/s10764-013-9725-5) Table S1, carries South Luangwa NP's coordinates (Zambia). Those coordinates are not used. Keller 2010 and Zinner 2011 give -17.212, 31.399.
- **Michiru**, [Zinner et al., 2011](https://doi.org/10.1007/978-1-4419-7403-7_7): longitude 34.567 against 34.917 in Zinner 2009 and Kopp 2014, 38 km apart. The Zinner 2011 value is not used.
- **Nyanga and Vumba** (Zimbabwe; same values in four papers): the "Nyanga" point lies 7 km from the Vumba Mountains, and the "Vumba" point lies 36 km from Nyanga NP. The labels are probably swapped. Both sites are kept outside the two areas (`ZW.nyanga`, `ZW.vumba`) and carry a note.
- **[Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207) S2 Table:**
  - "Choma" lies about 150 km SW of Choma town, near Livingstone.
  - "Loskop Dam" lies about 150 km NW of the reserve.
  - Both are kept as unparented sites.
  - [Sithaldeen et al., 2009](https://doi.org/10.1016/j.ympev.2009.07.038) Table 1 gives the same "Choma District" point (map 36/37), so the two papers agree; the point is still about 150 km from Choma town.
  - Their "Dwarsrivier" (29.75°E, 23.45°S, Limpopo) is labelled Mountain Fynbos, a Western Cape vegetation type; this is unresolved.
- **[Keller et al., 2010](https://doi.org/10.1002/ajpa.21209) Table 1:**
  - "Otjiwarongo" (no. 49) repeats the coordinates of "North of Okahandja" (no. 2); Otjiwarongo no. 26 has its own.
  - Karibib (no. 50) and Klippberg (no. 54) share coordinates.
  - These are kept as published.
- **[Wildman et al., 2004](https://doi.org/10.1016/j.ympev.2003.12.014):**
  - Masai Mara longitude printed "35°40′ S" (read as E). That point is 69 km from the reserve point.
  - Mikumi is given as 7°S 36°E, 133 km from the park; Zinner 2011's "Mik" copies it.
  - Abha, Baha and Taif are whole degrees.
- **Coarse values.** Amboseli "Amb" (-2.29, 37.39; Zinner/Kopp) lies 43 km NE of the park point. Kruger (-25.0, 31.7) and Diani and Chololo (2 decimals) are treated as `approx`.

## Gaps

- **No coordinates:**
  - Issa Valley (`TZ-issa`).
  - Filoha (`ET-filoha`).
  - WaNPRC.
  - The Johannesburg-area samples in [Ferreira da Silva et al., 2026](https://doi.org/10.1007/s10329-026-01309-5) (`ZA-johannesburg`; Table S4 not seen).
- **[Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153):** linked by locality name only. Its Kinda samples are mapped to `ZM-kafue` by inference, and its chacma (griseipes) site is not resolved. Sample-level coordinates are in its supplement, which has not been extracted.
- **[Pizzigalli et al., 2026](https://doi.org/10.1038/s41437-026-00880-3):** its ten Guinea-baboon demes are 70-km aggregates of earlier sampling (largely Kopp 2014 and Ferreira da Silva 2018 sites). The demes themselves have no coordinates here.
- **Not in the gazetteer:**
  - Fossil localities ([Gilbert et al., 2018](https://doi.org/10.1016/j.jhevol.2018.04.012)).
  - Country-level museum specimens ([Roos et al., 2021](https://doi.org/10.1002/ajpa.24186): Sierra Leone, CAR, Somaliland).
  - The sample origins in the [Rogers et al., 2019](https://doi.org/10.1126/sciadv.aau6947) supplement.
