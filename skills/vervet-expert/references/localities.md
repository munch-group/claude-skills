# Vervet study localities: names, coordinates, distances

A gazetteer of every place the summarised papers sample or name, so that
different names for one place can be recognised and distances between
populations computed instead of guessed.

## Files

- `localities.tsv`: one row per locality.
  - **area**: a park, field site, island, region or colony, e.g. `ZA-samara`, `KN-st-kitts` or `ET-bale`.
  - **site**: a sampling point inside an area (`ET-bale.harenna`) or outside any named area (`ZA.bedford`). The parent area is in `parent`.
  - Columns: `aliases` (other names and paper codes), `taxa` (as sampled), `papers` (slugs of summaries that mention it), `precision`, `coord_source`, `note`.
- `locality-mentions.tsv`: one row per paper × place, with the code and name **as written in that paper**, the coordinates it gives, the sample size, and the locality it links to (`km_from_locality` = how far the paper's own coordinate is from the canonical one).
- `../scripts/geo.py`: lookups and great-circle distances. Python standard library only.
- Every summary has a `Sites:` line with the locality ids it uses.

## Answering questions

Always run the script; do not estimate distances from memory.

```
python3 scripts/geo.py find Samara           # what is this place, which ids?
python3 scripts/geo.py show ET-bale          # record, its sites, and every paper's name/code for them
python3 scripts/geo.py paper mekonnen-2018-bale
python3 scripts/geo.py dist KN-st-kitts BB-barbados KN-nevis   # matrix; St Kitts–Nevis 25.7 km
python3 scripts/geo.py near ZA-samara --n 5  # nearest wild localities
python3 scripts/geo.py within -29.5 30.4 50  # around a point
```

- **Same population under different names?** `show` the area. If two papers' names or codes resolve to the same site, or to sites in the same area, it is the same sampled population. Sites less than 1 km apart are merged into one site. Report the distance anyway when it matters.
- **State the precision with every distance.**
  - `point`: a sampling coordinate from a paper's table.
  - `minute`: degree-minute coordinates, about 2 km.
  - `area`: a gazetteer point for a whole park, island or town.
  - `centroid`: the mean of an area's sampled sites.
  - `approx`/`degree`: rounded values, tens of kilometres to about 100 km.
- **Captive colonies** (`US-vrc`, `KN-sbrf`, `DE-pei`) are not wild populations. `near` and `within` skip them unless `--captive` is given. The Vervet Research Colony's founders came from St Kitts and Nevis (`KN-st-kitts`, `KN-nevis`).

## Where the coordinates come from

1. **Sample tables** from the papers and their open-access supplements:
   - [Haus et al., 2013a](https://doi.org/10.1002/ajp.22113): Table SI (field samples and museum specimens; museum rows are marked in the note).
   - [Haus et al., 2013b](https://doi.org/10.1007/s10764-013-9717-5): Table I.
   - [Mekonnen et al., 2018](https://doi.org/10.1186/s12862-018-1217-y): Additional file 2.
   - [Seshadri et al., 2024](https://doi.org/10.3390/genes15111359): Table S1 (these appear to be consortium genomes also used by Warren et al. and Svardal et al.).
   - [Turner et al., 2018](https://doi.org/10.1002/ajpa.23459): Table 1, 61 trapping locations.
   - [Coetzer et al., 2018](https://doi.org/10.7717/peerj.4953): Table S1.
   - [Almeida et al., 2024](https://doi.org/10.3390/genes15040504): Table S1, which also lists reference sequences from other papers with their coordinates.
   - Samara from running text in [Minkner et al., 2018](https://doi.org/10.1093/jhered/esy048) and [Henzi et al., 2025](https://doi.org/10.1002/ajp.23527).

   Values are as published, except for fixing text-extraction artefacts.
2. **Areas.** Coordinates come from Wikidata, with the item id in `coord_source`. An area point more than 80 km from all of its sites is replaced by the centroid of the sites.
3. **Papers without coordinates.** The Caribbean, Bijagós and colony papers, and [Turner et al., 2016a](https://doi.org/10.1002/ajpa.22825) (South African region codes), are linked by name to areas.

The build scripts and their inputs are in `curation/vervet-expert/` and are not packaged with the skill. Rebuild with `build_localities.py`, then `add_site_lines.py`. `sites/qc_report.md` lists everything the automatic checks flagged.

## Name traps

- **South African site codes differ between papers.** [Coetzer et al., 2018](https://doi.org/10.7717/peerj.4953) says it follows [Turner et al., 2016a](https://doi.org/10.1002/ajpa.22825), but its codes do not match: C1 is Sandveld/Bloemhof in Coetzer and Parys in Turner; C2 is Soetdoring in Coetzer and Bloemhof in Turner (Turner's Soetdoring is C3); SC1 is Shamwari in Coetzer and Oribi in Turner (Turner's Shamwari is SC2). Use the locality ids (`ZA-bloemhof`, `ZA-soetdoring`, `ZA-shamwari`, `ZA-parys`, `ZA-oribi`), never the codes.
- **Accra plains / Shai Hills** (`GH-shai-hills`): *C. tantalus* with *C. sabaeus* mtDNA, west of the Volta ([Haus et al., 2013a](https://doi.org/10.1002/ajp.22113)). [Almeida et al., 2024](https://doi.org/10.3390/genes15040504) lists the same samples as *C. sabaeus*.
- **Bale monkey sites.** Continuous-forest (CF) sites are in and around the Bale Mountains (`ET-bale`, Harenna); fragmented-forest (FF) sites lie further west. Sof Omar (`ET-sof-omar`) is a vervet (*C. pygerythrus*) site east of the Bale Mountains, not a Bale monkey site.
- **St Kitts vs Nevis.** "St. Kitts and Nevis" in colony papers is linked to `KN-st-kitts`; Nevis is a separate island 26 km away (`KN-nevis`). Barbados is about 550–575 km from both.
- **Kwela Lodge** (KwaZulu-Natal): Seshadri 2024 gives 30.361°E, Turner 2018 gives 31.36°E, about 10 km offshore. The Seshadri value is used.
- **Same name, different places:** two "Lake Tana" points 63 km apart (Turner 2018; the 12.0266, 37.0266 point repeats its decimals and may be a copy error), two "Samburu" points 78 km apart, and four "Boé NP" sites up to 53 km apart in Guinea-Bissau.
- **Shared coordinates** in [Turner et al., 2018](https://doi.org/10.1002/ajpa.23459) Table 1: Geelhoutbos = Rooiplatt, Loristo = Woodhill, Futululu = Maurann Farm, Blyde Resort = Potholes. Kept as published.

## Coordinate problems found (handled in `corrections.tsv`)

- **Gashaka Gumti NP** (Nigeria), [Haus et al., 2013a](https://doi.org/10.1002/ajp.22113) and [2013b](https://doi.org/10.1007/s10764-013-9717-5): 11.197, 31.739 is a point in South Sudan; the values are Shiwa N'gandu's (Zambia) without the minus sign. Not used; linked to `NG-gashaka`.
- **Niokolo Koba NP** (Senegal), both Haus papers: longitudes lack the minus sign. Not used; linked to `SN-niokolo-koba`. Almeida 2024 gives them correctly.
- **Comoé-Léraba** (Burkina Faso), Haus 2013a: one point lacks the minus sign on the longitude. Not used.
- **Kimana and Naivasha** (Kenya), Seshadri 2024: latitudes lack the minus sign. Not used; Turner 2018 gives -2.80 and -0.717.
- **Arba Minch and Sof Omar**, Mekonnen 2018 Additional file 2: the two coordinates are swapped with each other. Not used; Haus 2013a gives them correctly.
- **Other notes kept with the mentions:** Podor (given as Mauritania; the town is in Senegal); "W of Lake Albert" (given as Uganda; west of the lake is DR Congo); Seshadri 2024 Bensa and Odobullu rows have country and site columns swapped; Mekonnen 2018 Harenna n = 10 vs 12, Bokata coded BO vs BK.

## Gaps

- **No coordinates:** St Kitts Biomedical Research Foundation (`KN-sbrf`), Ganogo Island (`GW-ganogo`), the Mpumalanga Lowveld region (`ZA-lowveld`) and southern mainland Guinea-Bissau (`GW-south`).
- **Supplements not seen:** [Svardal et al., 2017](https://doi.org/10.1038/ng.3980) Supplementary Data 1 (163 sampling localities) and [Warren et al., 2015](https://doi.org/10.1101/gr.192922.115) Table S14. These papers are linked only to the Caribbean islands.
- **Turner 2016a** sites are linked by name only; its Table 3 gives no coordinates.
