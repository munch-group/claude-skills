# Module catalogue

gwf analysis modules made from munch-group-tool, generated from each
module's `module.yml` by `scripts/build_catalogue.py` (do not edit by hand).
Add a module to a project with `pixi run add-module <name>` (the newest
release; `--from ../<name>` in a walls box) and use released versions. Each
module's full settings are in its `docs/configuration.qmd` and `SCHEMA`, its
outputs in `docs/outputs.qmd`; docs are published at
`https://munch-group.github.io/<name>/`.

## ghostcatcher — ghost admixture and local ancestry from Relate genealogies with GhostCatcher

- Repo: https://github.com/munch-group/ghostcatcher · v0.1.0 · new
- Tasks: ghost admixture, ghost introgression, archaic introgression, local ancestry, admixture dating, admixture proportions, coalescence rates, GhostCatcher, GhostBuster
- Inputs:
  - per-chromosome ({chrom}) .anc and .mut files of Relate (the relate module's popsize step; its .trees files do not work) and genetic maps (Relate's or HapMap's format)
  - poplabels; target populations or samples; optional reference populations and BED file of regions to leave out
- Outputs:
  - steps/ghostcatcher/<analysis>/k<K>/: local_ancestry.tsv.gz (posterior per haplotype and window), summary.tsv (proportions, expected R2, admixture time), coal.txt (coalescence rates per component), dating_<model>.tsv
  - steps/ghostcatcher/<analysis>/cv/cross_validation.tsv: held-out likelihood per number of components (optional)
- Main settings: `targets`, `references`, `mode`, `sources`, `num_clusters`, `hmm`, `cross_validation`, `years_per_generation`, `start_time`, `end_time`, `masking_threshold`, `mask_regions`, `dating`
- Notes: Relate trees only (GhostCatcher reads Relate's edge metadata), and the genetic map must vary along the chromosome. The time range defaults suit humans. Unsupervised (ghost sources), supervised (sampled sources) and fixed-proportion modes. No ghost reference genome is needed. Tested on simulated data and GhostCatcher's human example, not yet on a real non-human data set.

## itrails — TRAILS coalescent HMM with iTRAILS (incomplete lineage sorting, gene-tree topologies along the genome)

- Repo: https://github.com/munch-group/itrails · v1.0.0 · stable
- Tasks: incomplete lineage sorting, ILS, TRAILS, iTRAILS, coalescent HMM, gene-tree topologies, speciation times, ancestral population sizes
- Inputs:
  - four-genome MAF alignment (species A, B, C, outgroup), or phased VCFs plus a reference FASTA (vcf2maf writes one haplotype per sample)
  - iTRAILS config (parameter ranges, species_list)
- Outputs:
  - optimize/{name}.best_model.yaml (fitted sizes and split times)
  - viterbi/{name}.viterbi.csv and posterior/{name}.posterior.csv, concatenated across windows
- Main settings: `window_size`, `block_size`, `regions`, `haplotype`, `config`
- Notes: The example is slow, so the smoke run uses test/smoke/ (about 15 minutes).

## recalling — read mapping, sex-aware variant calling and joint genotyping with GATK

- Repo: https://github.com/munch-group/recalling · v0.1.0 · new
- Tasks: read mapping, variant calling, genotyping, joint genotyping, GATK, HaplotypeCaller, bwa, sex check, gVCF
- Inputs:
  - reference FASTA (path or URL, with checksums)
  - sample table (sample, sex, r1, r2, checksums; local FASTQs or URLs such as ENA)
  - regions table, committed after the sex check
- Outputs:
  - per-sample BAMs and gVCFs; sex/samples.tsv (sex check)
  - cohort VCFs per batch and region class (autosomes, X, Y, PAR, mitochondria)
- Main settings: `gigabytes_per_shard`, `chunk_size`, `segments_per_group`, `keep_intermediate`, `scratch`
- Notes: The primate diversity panel's pipeline with the paper's tool versions (gatk4 4.4.0.0, bwa 0.7.17; linux-64 only). Two stages by design - without regions, or with a sample lacking sex, an analysis stops after the sex check. Tested on simulated data only (URL downloads, Slurm scratch and a real genome untested). Smoke run about 20 minutes.

## relate — genealogies, population sizes and selection with Relate (ARG inference)

- Repo: https://github.com/munch-group/relate · v1.0.0 · stable
- Tasks: ARG inference, genealogies, tree sequence, Relate, population size history, coalescence rates, selection scan
- Inputs:
  - per-chromosome ({chrom}) phased VCF, ancestral genome, mask and genetic map
  - poplabels; populations to run; haploid_chromosomes (X in males)
- Outputs:
  - steps/relate/: .anc/.mut, coalescence rates, selection p-values and a tskit .trees per chromosome and population
- Main settings: `mutation_rate`, `years_per_generation`, `effective_size`, `relate_memory`
- Notes: Relate is not on conda and its download needs a licence accepted (academic use), so save the archive as downloads/relate_v1.2.4_x86_64_static.tgz; the smoke run is local only (smoke_in_ci false).

## rfmix — local ancestry inference with RFMix

- Repo: https://github.com/munch-group/rfmix · v1.0.0 · stable
- Tasks: local ancestry, local ancestry inference, admixture tracts, RFMix
- Inputs:
  - phased VCF(s) per set of chromosomes
  - {'sample_map': 'reference sample <tab> population'}
  - {'query_samples': 'file with one sample per line, or a list'}
  - genetic map per set of chromosomes
- Outputs:
  - steps/rfmix/: RFMix .msp.tsv, .fb.tsv, .Q and .sis.tsv per chromosome
- Main settings: `min_maf`, `em_iterations`, `generations`, `reanalyze_reference`
- Notes: rfmix_workflow() keeps the pre-template Python interface for old parent workflows. Smoke run about 2 minutes.

## tsinfer — tree sequences (ARGs) inferred with tsinfer and dated with tsdate

- Repo: https://github.com/munch-group/tsinfer · v0.1.0 · new
- Tasks: ARG inference, tree sequence, genealogies, tsinfer, tsdate, dating mutations, allele ages, node times
- Inputs:
  - per-chromosome ({chrom}) phased VCF, ancestral genome (FASTA), optional mask and genetic map
  - poplabels (population per individual); populations to include; haploid_chromosomes (X in males)
- Outputs:
  - steps/tsinfer/: per analysis and chromosome a VCF Zarr, tsinfer's tree sequence (inferred.trees) and the dated one (dated.trees, generations); round2/ with iterations: 2
- Main settings: `mutation_rate`, `iterations`, `recombination_rate`, `mismatch_ratio`, `lowercase_ancestral`, `site_filter`
- Notes: Same inputs as the relate module. tsdate and bio2zarr come from PyPI; bio2zarr is pinned to 0.1.7, the last release on zarr 2, which tsinfer 0.5 needs. Matching is the slow step; the batch API for very large samples is not used.
