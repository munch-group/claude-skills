# Sithaldeen et al. 2015: Pleistocene aridification and chacma baboon mtDNA structure

- **Citation:** [Sithaldeen et al., 2015](https://doi.org/10.1371/journal.pone.0123207). Pleistocene aridification cycles shaped the contemporary genetic architecture of southern African baboons. *PLoS ONE* 10(5): e0123207.
- **DOI:** 10.1371/journal.pone.0123207
- **Species:** P. ursinus sensu lato: the ursinus (PU) and griseipes (PG) mitochondrial lineages. P. cynocephalus and P. kindae used for context.
- **Population / site:** 29 localities in southern Africa (South Africa, Namibia, Botswana and others).
- **Sites:** `BW-moremi` (1 site), `ZA-augrabies` (1 site), `ZA-blyde` (1 site), `ZA-cape-peninsula` (1 site), `ZA-imfolozi` (1 site), `ZA-kruger` (1 site), 22 further sites outside named areas — 28 sampling sites in all: `scripts/geo.py paper sithaldeen-2015-aridification`
- **Data:**
  - Faecal mtDNA from 135 individuals.
  - D-loop (520 bp) at fine spatial scale.
  - "Brown" region (896 bp: ND4–tRNAs–ND5), previously reported in Sithaldeen et al. 2009.
- **Methods:** Coalescent isolation-with-migration analysis (PU vs PG); Bayesian skyline plots of female Ne; NeighbourNet; BAPS spatial clustering; AMOVA; Alleles in Space landscape plots; neutrality tests (Tajima's D, R2).
- **Main findings:**
  1. PU and PG diverged with minimal, if any, migration since: the text says the migration posterior peaks at zero in both directions, though the Fig. 3 caption calls the PU→PG estimate equivocal.
     - TMRCA 1.39 Ma (HPD 0.43–2.48).
     - Female Ne: PU 261,000, PG 317,000.
  2. The authors propose that expansion of the arid Kalahari during intense aridification (~2.5–1.7 Ma) split the chacma lineages, which now encircle the south-central Kalahari to the SW (ursinus) and NE (griseipes). Baboons need perennial water and sleeping cliffs, so the Kalahari interior excludes them.
  3. Substructure:
     - D-loop structure: PU has three clades (PU1–3) and PG two (PG1–2).
     - AMOVA: ~45% of variation lies between PU and PG and ~31% among the five clades.
     - The patterns fit contraction into refugia and later recolonisation:
       - PU3: Cape Fold mountains / SW Cape refugium.
       - PU2: Kuruman Hills.
       - PG2: Drakensberg-bounded east.
  4. Demography (Bayesian skyline plots):
     - PU grows from ~800 ka (faster after ~460 ka), slows ~160 ka and declines from ~90 ka.
     - PG2 grows ~600–180 ka, then declines.
     - PG1 declines from ~600 ka.
     - All clades decline into the Holocene, especially over the last ~20 kyr (LGM).
  5. Taxonomy: the authors argue the two lineages are as distinct as other baboon species and suggest Papio ursinus (SW) and Papio griseipes (NE) might deserve species rank, pending nuclear data. Griseipes shares its origin with kindae and cynocephalus and probably has ongoing gene flow with them.
- **Caveats / notes:**
  - mtDNA only (female history). The very wide TMRCA interval limits the link to specific climate events.
  - The species-split proposal conflicts with nuclear evidence that griseipes is chacma-like in nuclear ancestry but carries yellow-type mtDNA (keller-2010-southern, sorensen-2023-coancestry). The paper notes that ongoing gene flow from the north complicates PG.
- **Topics:** chacma baboon, griseipes, ursinus, mtDNA, D-loop, phylogeography, Kalahari, aridification, Pleistocene, refugia, Bayesian skyline, demography, taxonomy, southern Africa
- **Source read:** full text (PMC, published version; OA)
- **Summary written:** 2026-12-17
