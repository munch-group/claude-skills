# Sørensen et al. 2023: genome-wide coancestry and male-driven reticulation

- **Citation:** [Sørensen et al., 2023](https://doi.org/10.1126/science.abn8153). Genome-wide coancestry reveals details of ancient and recent male-driven reticulation in baboons. *Science* 380: eabn8153. (Corresponding authors include Munch, Roos, Rogers, Marques-Bonet, Farh.)
- **DOI:** 10.1126/science.abn8153
- **Species:** All six Papio species; 2 geladas as outgroup.
- **Population / site:** 225 wild baboons from 19 localities; 18 local populations with several individuals. Dense sampling in Tanzania. Localities include:
  - **Olive:** Gog (Ethiopia), Aberdare, Serengeti, Gombe, Ngorongoro, Arusha, Lake Manyara, Tarangire.
  - **Yellow:** western Tanzania (Mahale, Katavi, Issa Valley) and eastern Tanzania (Mikumi, Selous, Ruaha, Udzungwa).
  - **Other species:** Kinda (Zambia), chacma (gray-footed, P. ursinus griseipes), hamadryas (Filoha) and Guinea (Niokolo Koba).
- **Sites:** range-wide, 19 localities in 5 countries (Ethiopia, Kenya, Senegal, Tanzania, Zambia) — `scripts/geo.py paper sorensen-2023-coancestry`
- **Data:** Blood-derived WGS at >30× (NovaSeq 6000) mapped to Panu_3.0 and Mmul_10. Autosomal, X and Y SNVs, complete mitogenomes, and polymorphic Alu and LINE-1 insertions.
- **Methods:**
  - Phasing: WhatsHap and SHAPEIT.
  - Population structure: PCA, ADMIXTURE, fastSTRUCTURE.
  - Trees: IQ-TREE for autosomes, X, Y and mtDNA; ASTRAL on 50- and 500-kb window trees.
  - Coancestry and recent admixture: ChromoPainter/fineSTRUCTURE coancestry; Globetrotter for recent admixture.
  - f-statistics: admixture graphs and outgroup f3 in ADMIXTOOLS 2.
  - Demography: MSMC2 (μ = 0.9 × 10⁻⁸ per bp per generation, generation time 11 years).
  - Sex bias: chromosome X vs chromosome 8 ancestry profiles in females.
  - Selection and functional variants: PLINK for species-enriched SNVs; OmegaPlus sweep scan; windowed FST with GO enrichment.
- **Main findings:**
  1. The primary split is north (hamadryas, olive, Guinea) vs south (Kinda, yellow, chacma). Divergence is greater among southern than among northern species. ADMIXTURE prefers K = 7.
  2. Ne was ~100,000 and the same for all localities until ~1.0–1.2 Ma; afterwards northern Ne fell below southern Ne. This supports a southern origin with serial founder events to the north and then west. Guinea baboons have the lowest heterozygosity (range across species 0.0006–0.0026 per bp, mean 0.0018), consistent with being at the leading edge of that dispersal.
  3. Western Tanzanian yellow baboons (Mahale, Katavi) are the first non-human primate population shown to carry ancestry from three lineages: Kinda, eastern yellow and southern olive. They resemble Kinda in some traits (smaller size, pink periocular skin, occasional white infants). Their Y chromosomes cluster mostly with Kinda.
  4. X vs chromosome 8 ancestry shows male-biased gene flow. Western yellow baboons were produced mainly by eastern yellow and olive males entering the Kinda range, so Kinda ancestry is retained more on the X. Northern chacma, including gray-footed chacma, formed through male-biased admixture of chacma ancestors into the southern yellow range. This matches mtDNA clade B shared by southern yellow and northern chacma. Kinda carry about twice as much western-yellow ancestry on the X as on chr8. Each comparison is significant by paired t-test; the ancestry fractions are given in the paper's text and its Fig. 5.
  5. Contrary to Rogers et al. 2019, Kinda baboons are not a recent north × south fusion. They are genetically distinct in PCA, basal in Y-chromosome trees, and share no olive mtDNA or Y. The authors propose they are close to the ancestral form, with the genus originating in tropical southern Africa. Kinda share more polymorphic Alu insertions with geladas than other Papio do.
  6. Conspecific populations with the same phenotype differ in introgression. Examples: Mikumi vs Ruaha yellow baboons; Ethiopian Gog vs Tanzanian olive baboons; Serengeti olive is genetically closer to Gombe and Aberdare than to nearby Ngorongoro and Lake Manyara.
  7. Globetrotter detects recent admixture (<56 generations among eight regional groups; <95 among 14 populations). Directions detected include Gog → southern olive, southern olive → eastern yellow, Kinda ↔ chacma, Kinda ↔ western yellow, and olive ↔ yellow at Tarangire, Ruaha and Gombe.
  8. Only 58–70% of window gene trees match the species tree at the quartet level. The authors attribute this to both ILS and gene flow. Complex admixture graphs with more than two events did not replicate.
  9. Mito-nuclear discordance supports nuclear swamping by immigrant males as a major process.
  10. Candidate species-specific variants:
      - PRSS8 missense: allele frequency 0.96 in hamadryas, 0.02 in Gog olive; sodium reabsorption, a possible arid adaptation.
      - NRXN1 missense: fixed in hamadryas and Guinea, the two multilevel, male-philopatric species; social behaviour.
      - ASIP missense: fixed in Kinda; coat colour.
      - Kinda vs yellow high-FST windows are enriched for skeletal and limb development (a HOXA cluster on chr3) and male sexual differentiation.
- **Caveats / notes:** This is the main reference for whole-genome population structure across Papio. It revises the Kinda-fusion model of rogers-2019-genomes. Admixture-graph topologies beyond two events were not stable. The authors note that the olive–Guinea interface, southern African chacma and the northern savanna belt remain unsampled. In the text, the X vs chr8 ancestry fractions appear in the order chr8 then X; I worked that order out from the stated direction of each comparison.
- **Topics:** whole-genome sequencing, population structure, ChromoPainter, Globetrotter, X vs autosome ancestry, sex-biased admixture, nuclear swamping, Kinda origin, western yellow baboons, three-way admixture, MSMC2, Y chromosome, mtDNA, Alu, LINE-1, PRSS8, NRXN1, ASIP, Tanzania
- **Source read:** full text (published version)
- **Summary written:** 2026-12-17
