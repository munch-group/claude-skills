# Module catalogue

gwf analysis modules made from munch-group-tool. Pin the version given
(`git checkout vX.Y.Z` in `modules/<name>`). Each module's full settings
are in its `docs/configuration.qmd` and `SCHEMA`; its outputs in
`docs/outputs.qmd`; docs are published at
`https://munch-group.github.io/<name>/`.

TODO: generated from module metadata by scripts/build_catalogue.py once
munch-group-tool has the metadata format; written by hand until then.

## rfmix — local ancestry inference

- Repo: https://github.com/munch-group/rfmix · version v1.0.0 · stable
- Does: per analysis and set of chromosomes, extracts the reference panel
  and query samples into BCFs (bcftools) and runs RFMix per chromosome.
- Inputs: phased VCF(s) per set, `sample_map` (reference sample, tab,
  population), `query_samples` (file or list), a genetic map per set.
- Outputs: `steps/rfmix/` (RFMix `.msp.tsv`, `.fb.tsv`, `.Q`, `.sis.tsv`
  per chromosome).
- Main settings: `min_maf`, `em_iterations`, `generations`,
  `reanalyze_reference`; resources per step (`prep`, `rfmix`).
- Notes: `rfmix_workflow()` keeps the pre-template Python interface for old
  parents. Smoke run: about 2 minutes.

## itrails — TRAILS coalescent HMM (incomplete lineage sorting along the genome)

- Repo: https://github.com/munch-group/itrails · version v1.0.0 · stable
- Does: fits the TRAILS model with iTRAILS to a four-genome alignment
  (species A, B, C, outgroup) and decodes gene-tree topologies.
  Steps: vcf2maf (optional), split, optimize, viterbi, posterior, concat.
- Inputs: a MAF alignment, or phased VCFs plus a reference FASTA (vcf2maf
  writes the first haplotype of each sample onto the reference); an
  iTRAILS config (parameter ranges, `species_list`).
- Outputs: `optimize/{name}.best_model.yaml`, `viterbi/{name}.viterbi.csv`,
  `posterior/{name}.posterior.csv`, concatenated across windows.
- Main settings: `window_size`, `block_size`, `regions`, `haplotype`,
  `config`.
- Notes: slow example, so the smoke run uses `test/smoke/` (~15 min).
  Used by baboon-itrails.

## relate — genealogies, population sizes, selection (ARG inference)

- Repo: https://github.com/munch-group/relate · version v1.0.0 · stable
- Does: per analysis, chromosome and population: PrepareInputFiles.sh,
  Relate, EstimatePopulationSize.sh, DetectSelection.sh, and a tskit tree
  sequence.
- Inputs: per-chromosome `{chrom}` paths: VCF, ancestral genome, mask,
  genetic map; poplabels; populations; `haploid_chromosomes` (X in males).
- Outputs: `steps/relate/` (.anc/.mut, coalescence rates, selection
  p-values, .trees).
- Main settings: `mutation_rate`, `years_per_generation`, `effective_size`,
  `relate_memory`.
- Notes: Relate is not on conda and its download needs a licence box
  ticked: the archive must be saved as
  `downloads/relate_v1.2.4_x86_64_static.tgz`; `smoke_in_ci: false`.
  Used by relate1Kgenomes.

## recalling — read mapping, sex-aware variant calling, joint genotyping (GATK)

- Repo: https://github.com/munch-group/recalling · version v0.1.0 · new
  (tested on simulated data only; URL downloads, Slurm scratch and a real
  genome untested)
- Does: the primate diversity panel's pipeline with the paper's tool
  versions: reference, reads, bwa mem mapping, duplicate removal,
  coverage, sex check, HaplotypeCaller with per-region ploidy by sex (X, Y,
  PAR, mitochondria), GenomicsDB joint genotyping, concat.
- Inputs: a reference (path or URL, with checksums), a sample table
  (sample, sex, r1, r2, checksums; local paths or URLs, e.g. ENA), a
  regions table (committed after the sex check).
- Outputs: per-sample BAMs and gVCFs, `sex/samples.tsv`, cohort VCFs per
  batch and region class.
- Two stages by design: without `regions` (or with a sample lacking `sex`)
  an analysis stops after the sex check; commit regions and sexes, then
  call.
- Notes: linux-64 only (gatk4 4.4.0.0, bwa 0.7.17); smoke run ~20 minutes.
