# Glossary: taxa, clade labels, terms and resources

Names as the summarised papers use them, and how they map onto each other.
Places (study sites, parks, sampling codes) are in the locality gazetteer
instead: use `scripts/geo.py find NAME` and
[localities.md](localities.md).

Where a mapping below is my own inference and no paper states it, it is
marked *(inferred)*.

## The six species

The skill uses six species, the scheme of
[Haus et al., 2013a](https://doi.org/10.1002/ajp.22113) and
[Seshadri et al., 2024](https://doi.org/10.3390/genes15111359). Several
genome papers instead treat them as subspecies of one *Chlorocebus
aethiops* ([Warren et al., 2015](https://doi.org/10.1101/gr.192922.115);
[Pfeifer, 2017](https://doi.org/10.1093/molbev/msx056)).

| Species | Common names | As a subspecies (older or genome papers) | Subspecies or forms named in the papers |
|---|---|---|---|
| *C. sabaeus* | green monkey, callithrix | *C. aethiops sabaeus*, *Cercopithecus aethiops sabaeus* | Caribbean (St Kitts, Nevis, Barbados) and Cabo Verde populations are introduced *C. sabaeus* |
| *C. tantalus* | tantalus | *C. a. tantalus* | *budgetti*, *marrensis*, *tantalus* ([Haus et al., 2013a](https://doi.org/10.1002/ajp.22113)); undescribed western form, name *chrysurus* discussed ([Haus et al., 2013b](https://doi.org/10.1007/s10764-013-9717-5)) |
| *C. aethiops* | grivet | *C. a. aethiops* | *ellenbecki* and *matschiei* types are genetically *C. aethiops*, possibly synonyms ([Haus et al., 2013a](https://doi.org/10.1002/ajp.22113)) |
| *C. djamdjamensis* | Bale monkey | not sampled in the subspecies-scheme genome papers | continuous-forest (CF) and fragmented-forest (FF) populations |
| *C. pygerythrus* | vervet | *C. a. pygerythrus* | *hilgerti* (East Africa), *excubitor*, *nesiotes*, *rufoviridis*, *pygerythrus*; in South Africa also *cloeti* (southern coast) |
| *C. cynosuros* | malbrouck | *C. a. cynosurus* (note spelling) | |

- **"African green monkey" (AGM), "vervet", *Cercopithecus aethiops*:**
  used for any *Chlorocebus* in older and biomedical papers. In colony
  papers (VRC) "vervet" means Caribbean-origin *C. sabaeus*
  ([Huang et al., 2015](https://doi.org/10.1186/s12915-015-0152-2)).
- ***hilgerti*:** placed in *C. pygerythrus* by morphology, but genomes
  put it in its own clade, sister to *C. p. pygerythrus* + *C. cynosuros*,
  which "may justify" species rank
  ([Seshadri et al., 2024](https://doi.org/10.3390/genes15111359)), and
  *pygerythrus* and *cynosuros* are closer to each other than either is
  to *hilgerti* ([Svardal et al., 2017](https://doi.org/10.1038/ng.3980)).
- **Grivet, malbrouck, tantalus, callithrix:** common names for
  *C. aethiops*, *C. cynosuros*, *C. tantalus* and *C. sabaeus*
  ([Pfeifer, 2017](https://doi.org/10.1093/molbev/msx056)).

## mtDNA clade labels

Cytochrome b clades C1–C9 of
[Haus et al., 2013a](https://doi.org/10.1002/ajp.22113). The authors
prefer nine clades; clades follow geography, not species. Later papers
reuse the labels (C2, C5 for the Bale monkey).

| Clade | Taxa and places | Range of described taxon |
|---|---|---|
| C1 | *C. tantalus* (Nigeria, CAR), *C. aethiops* from Woliso, *C. pygerythrus* (Uganda, Kenya) | *C. tantalus* |
| C2 | *C. aethiops* (Ethiopia, Eritrea), *ellenbecki*/*matschiei* types, djamdjamensis-like animals from Bubbe Kersa and Gossa, the djamdjamensis holotype, *C. pygerythrus* from Yabello; Bale monkey FF population | *C. aethiops* |
| C3 | *C. cynosuros* (Angola, NW Zambia), *C. pygerythrus* (NE Zambia) | *C. cynosuros* |
| C4 | *C. pygerythrus* (South Africa), *C. cynosuros* (S Zambia) | *C. p. pygerythrus* |
| C5 | *C. djamdjamensis*, Bale Mountains NP (CF population) | *C. djamdjamensis* |
| C6 | *C. pygerythrus* east of the Bale Mountains (Sof Omar) and Somalia | *C. p. hilgerti* |
| C7 | *C. sabaeus* west of the Volta and Oti; also *C. tantalus* from Shai Hills | *C. sabaeus* |
| C8 | *C. pygerythrus* (Kenya, Tanzania) | *C. p. rufoviridis* |
| C9 | *C. tantalus* east of the Volta/Oti (Ghana, Burkina Faso, Togo) | none described |

South African control-region clusters I, II, III
([Turner et al., 2016a](https://doi.org/10.1002/ajpa.22825)): I =
north, north-west, north-east (savannah); II = central plateau
(grassland); III = southern coastal belt (the proposed *cloeti* range).
These are unrelated to C1–C9 numbering.

## Terms

- **CF / FF:** Bale monkey populations in continuous bamboo forest (Bale
  Mountains) and in fragmented forest further west; FF carries
  grivet/vervet-clade mtDNA (C2) and a ~9.5% grivet gene-flow signal in
  its genome
  ([Mekonnen et al., 2018](https://doi.org/10.1186/s12862-018-1217-y);
  [Seshadri et al., 2024](https://doi.org/10.3390/genes15111359)).
- **SIVagm** and its strains **SIVsab, SIVtan, SIVgri, SIVver**: the
  simian immunodeficiency viruses of *C. sabaeus*, *C. tantalus*,
  grivets and vervets
  ([Wertheim and Worobey, 2007](https://doi.org/10.1371/journal.ppat.0030095)).
- **Nuclear swamping:** replacement of a population's nuclear genome by
  immigrant males while the original mtDNA persists; the explanation
  offered for one Y haplotype spanning two mtDNA clades in East Africa
  ([Haus et al., 2013b](https://doi.org/10.1007/s10764-013-9717-5)).
- **Terrestrial clade:** *Chlorocebus*, *Erythrocebus* and the
  *Cercopithecus lhoesti* group
  ([Xing et al., 2007](https://doi.org/10.1186/1741-7007-5-5)).

## Resources

- **VRC (Vervet Research Colony):** NIH-supported pedigreed colony founded
  in the 1970s–80s from 57 wild St Kitts and Nevis monkeys; >2,000
  members over nine generations
  ([Huang et al., 2015](https://doi.org/10.1186/s12915-015-0152-2)).
- **ChlSab1.1 / Chlorocebus_sabaeus 1.1 (GCA_000409795.2):** reference
  assembly from VRC male 1994-021; 29 autosomes (CAE1–CAE29), X and Y
  ([Warren et al., 2015](https://doi.org/10.1101/gr.192922.115)).
- **CAE*n*:** vervet chromosome *n* in ChlSab1.1 numbering.
- **BioProject PRJNA240242** (reads of the reference and VRC genomes) and
  **PRJEB7923** (VRC genotypes)
  ([Warren et al., 2015](https://doi.org/10.1101/gr.192922.115);
  [Huang et al., 2015](https://doi.org/10.1186/s12915-015-0152-2)).
- **Svardal 163-genome panel:** wild African and Caribbean genomes, median
  4.4× ([Svardal et al., 2017](https://doi.org/10.1038/ng.3980)).
