# Wall et al. 2022: pedigree-based crossover and noncrossover recombination in SNPRC olive baboons

- **Citation:** [Wall et al., 2022](https://doi.org/10.1093/gbe/evac040). High-resolution estimates of crossover and noncrossover recombination from a captive baboon colony. *Genome Biology and Evolution* 14(4): evac040.
- **DOI:** 10.1093/gbe/evac040
- **Species:** P. anubis (captive).
- **Population / site:** SNPRC colony, San Antonio: two pedigrees with large sibships (20 paternal + 17 maternal meioses), plus 36 unrelated olive baboons for LD.
- **Sites:** `US-snprc`
- **Data:** High-coverage WGS mapped to Panubis1.0 (batra-2020-assembly).
- **Methods:**
  - Crossover (CO) and noncrossover (NCO) detection from transmissions in the pedigrees.
  - LD-based recombination map with pyrho.
  - Detection of assembly errors from aberrant CO patterns.
  - GC-biased gene conversion test.
  - Maximum-likelihood NCO tract-length models: a single geometric distribution vs a mixture of two truncated geometrics.
- **Main findings:**
  1. Genetic map:
     - 842 autosomal COs (median resolution 7.7 kb).
     - Sex-averaged map 2,293 cM: 2,080 cM in males, 2,506 cM in females. 16% longer than the earlier microsatellite map, but shorter than human/great-ape maps (as for other Old World monkeys).
  2. Sex differences: near telomeres, male CO rates are elevated and female rates reduced. Male COs are 10–15× more frequent than female COs in the distal 5 Mb, versus <2-fold in humans. LD maps hide this.
  3. Assembly errors: CO patterns flag ~20 likely Panubis1.0 errors (16 inversions, 3 misplaced contigs, 1 translocation).
     - LD recombination is ~20× higher at the putative breaks, and corrected regions lose the spike.
     - This warns against trusting Hi-C scaffolding alone.
  4. NCO events:
     - 325 converted SNPs in 263 tracts (<10 kb). Rate 7.52 × 10⁻⁶ per site per generation: paternal 5.34 × 10⁻⁶, maternal 9.71 × 10⁻⁶. Similar to humans.
     - Of 10 apparent long (10–100 kb) NCO tracts, 9 coincide with assembly problems: long NCOs are mostly artefacts.
     - GC bias: 57.6% of informative tracts transmit G/C. More than 50%, but less than the ~68% in humans.
     - A marginal NCO–paternal age association (P = 0.036).
  5. Tract lengths:
     - A single geometric fits poorly; the estimated mean scales with the length cut-off (309, 182 and 58 bp for <10, <5 and <1 kb).
     - Mixture model: 99.8% of tracts have mean 24 bp and 0.2% mean 4.3 kb. Just 1.6% of tracts are >100 bp, but they account for 31.6% of converted sites.
     - LD-based NCO estimators that assume one geometric distribution may need revision.
- **Caveats / notes:**
  - Few meioses, so per-sex and age analyses are underpowered.
  - The text cites both supplementary table S2 and S3 for the assembly-error list.
  - The LD map from this paper underlies recombination analyses in vilgalys-2022-selection.
  - Cross-skill: general recombination and gene-conversion biology belongs with the meiosis and demographic-inference skills. This summary covers the baboon-specific resource.
- **Topics:** recombination, genetic map, crossover, noncrossover, gene conversion, GC-biased gene conversion, sex differences, pedigree, LD map, pyrho, Panubis1.0, assembly errors, SNPRC colony
- **Source read:** full text (PMC, published version; OA)
- **Summary written:** 2026-12-17
