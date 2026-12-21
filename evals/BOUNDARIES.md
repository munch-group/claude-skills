# Boundary questions: index

Routing tests for prompts that sit between two skills. Each question
lives in the eval file named in the last column. ⚠ marks a known weak
spot or an undecided boundary; tighten it once decided.

How to run: start a fresh session with all skills installed
(`scripts/install-local.sh`), ask the prompt, and note which skills
loaded. A test passes when every skill under Should load loaded (or at
least one, for 'any') and none under Should not load did.

| ID | Pair | Should load | May also load | Should not load | File |
|---|---|---|---|---|---|
| B01 | coalescent-theory ↔ phase-type-coalescent | coalescent-theory | none | phase-type-coalescent | `coalescent-theory` |
| B02 | coalescent-theory ↔ phase-type-coalescent | phase-type-coalescent | none | coalescent-theory | `phase-type-coalescent` |
| B03 ⚠ | coalescent-theory ↔ phase-type-coalescent | coalescent-theory, phase-type-coalescent (any) | none | none | `coalescent-theory` |
| B04 | arg-inference ↔ admixture-introgression | arg-inference | none | admixture-introgression | `arg-inference` |
| B05 | arg-inference ↔ admixture-introgression | admixture-introgression | none | arg-inference | `admixture-introgression` |
| B06 | arg-inference ↔ admixture-introgression | arg-inference, admixture-introgression | none | none | `arg-inference` |
| B07 | arg-inference ↔ demographic-inference | arg-inference | none | demographic-inference | `arg-inference` |
| B08 | arg-inference ↔ demographic-inference | demographic-inference | none | arg-inference | `demographic-inference` |
| B09 | arg-inference ↔ demographic-inference | arg-inference, demographic-inference | none | none | `arg-inference` |
| B10 | arg-inference ↔ simulation | simulation | none | arg-inference | `simulation` |
| B11 ⚠ | arg-inference ↔ simulation | arg-inference, simulation (any) | none | none | `arg-inference` |
| B12 | arg-inference ↔ simulation | arg-inference | simulation | none | `arg-inference` |
| B13 | simulation ↔ coalescent-theory | simulation | coalescent-theory | none | `simulation` |
| B14 | simulation ↔ coalescent-theory | coalescent-theory | none | simulation | `coalescent-theory` |
| B15 | simulation ↔ sex-chromosome-evolution | simulation | sex-chromosome-evolution | none | `simulation` |
| B16 | simulation ↔ admixture-introgression | simulation, admixture-introgression | none | none | `simulation` |
| B17 | phase-type-coalescent ↔ demographic-inference | phase-type-coalescent | none | demographic-inference | `phase-type-coalescent` |
| B18 | phase-type-coalescent ↔ demographic-inference | demographic-inference | none | phase-type-coalescent | `demographic-inference` |
| B19 | phase-type-coalescent ↔ demographic-inference | phase-type-coalescent, demographic-inference | none | none | `phase-type-coalescent` |
| B20 | coalescent-theory ↔ sex-chromosome-evolution | coalescent-theory | none | sex-chromosome-evolution | `coalescent-theory` |
| B21 | coalescent-theory ↔ sex-chromosome-evolution | sex-chromosome-evolution | coalescent-theory | none | `sex-chromosome-evolution` |
| B22 | coalescent-theory ↔ sex-chromosome-evolution | sex-chromosome-evolution | none | coalescent-theory | `sex-chromosome-evolution` |
| B23 | admixture-introgression ↔ sex-chromosome-evolution | admixture-introgression | none | sex-chromosome-evolution | `admixture-introgression` |
| B24 | admixture-introgression ↔ sex-chromosome-evolution | sex-chromosome-evolution | none | admixture-introgression | `sex-chromosome-evolution` |
| B25 | admixture-introgression ↔ sex-chromosome-evolution | admixture-introgression, sex-chromosome-evolution | none | none | `admixture-introgression` |
| B26 | coalescent-theory ↔ admixture-introgression | coalescent-theory | none | admixture-introgression | `coalescent-theory` |
| B27 | coalescent-theory ↔ admixture-introgression | admixture-introgression | coalescent-theory | none | `admixture-introgression` |
| B28 | coalescent-theory ↔ arg-inference | coalescent-theory | none | arg-inference | `coalescent-theory` |
| B29 | coalescent-theory ↔ arg-inference | arg-inference | none | coalescent-theory | `arg-inference` |
| B30 | coalescent-theory ↔ arg-inference | coalescent-theory, arg-inference | none | none | `coalescent-theory` |
| B31 | admixture-introgression ↔ baboon-expert | baboon-expert | none | admixture-introgression | `baboon-expert` |
| B32 | admixture-introgression ↔ baboon-expert | admixture-introgression | baboon-expert | none | `admixture-introgression` |
| B33 | admixture-introgression ↔ baboon-expert | baboon-expert | sex-chromosome-evolution, admixture-introgression | none | `baboon-expert` |
| B34 | demographic-inference ↔ meiosis-spermatogenesis | demographic-inference | none | meiosis-spermatogenesis | `demographic-inference` |
| B35 | demographic-inference ↔ meiosis-spermatogenesis | meiosis-spermatogenesis | none | demographic-inference | `meiosis-spermatogenesis` |
| B36 ⚠ | demographic-inference ↔ meiosis-spermatogenesis | meiosis-spermatogenesis | coalescent-theory, demographic-inference | none | `meiosis-spermatogenesis` |
| B37 | meiosis-spermatogenesis ↔ sperm-chromatin | meiosis-spermatogenesis | none | sperm-chromatin | `meiosis-spermatogenesis` |
| B38 | meiosis-spermatogenesis ↔ sperm-chromatin | sperm-chromatin | none | meiosis-spermatogenesis | `sperm-chromatin` |
| B39 | meiosis-spermatogenesis ↔ sperm-chromatin | sperm-chromatin | meiosis-spermatogenesis | none | `sperm-chromatin` |
| B40 | meiosis-spermatogenesis ↔ sperm-chromatin | meiosis-spermatogenesis, sperm-chromatin | none | none | `meiosis-spermatogenesis` |
| B41 | sex-chromosome-evolution ↔ meiosis-spermatogenesis | sex-chromosome-evolution | none | meiosis-spermatogenesis | `sex-chromosome-evolution` |
| B42 | sex-chromosome-evolution ↔ meiosis-spermatogenesis | meiosis-spermatogenesis | sex-chromosome-evolution | none | `meiosis-spermatogenesis` |
| B43 | sex-chromosome-evolution ↔ meiosis-spermatogenesis | sex-chromosome-evolution, meiosis-spermatogenesis | none | none | `sex-chromosome-evolution` |
| B44 | sex-chromosome-evolution ↔ sperm-chromatin | sperm-chromatin | none | sex-chromosome-evolution | `sperm-chromatin` |
| B45 | sex-chromosome-evolution ↔ sperm-chromatin | sex-chromosome-evolution, sperm-chromatin | none | none | `sex-chromosome-evolution` |
| B46 | baboon-expert ↔ sex-chromosome-evolution | baboon-expert | sex-chromosome-evolution | none | `baboon-expert` |
| B47 | baboon-expert ↔ meiosis-spermatogenesis | meiosis-spermatogenesis | none | baboon-expert | `meiosis-spermatogenesis` |
| B48 | sperm-chromatin | none | none | sperm-chromatin | `sperm-chromatin` |
| B49 | baboon-expert ↔ vervet-expert | baboon-expert | none | vervet-expert | `baboon-expert` |
| B50 | admixture-introgression ↔ vervet-expert | vervet-expert | none | admixture-introgression | `vervet-expert` |
| B51 | admixture-introgression ↔ vervet-expert | admixture-introgression | vervet-expert | none | `admixture-introgression` |
| B52 | baboon-expert ↔ vervet-expert | baboon-expert, vervet-expert | admixture-introgression | none | `vervet-expert` |
| B53 | munch-group-setup ↔ arg-inference | munch-group-setup | arg-inference, baboon-expert | none | `munch-group-setup` |
| B54 | munch-group-setup ↔ arg-inference | arg-inference | baboon-expert | munch-group-setup | `munch-group-setup` |
| B55 | munch-group-setup ↔ admixture-introgression | admixture-introgression | baboon-expert | munch-group-setup | `munch-group-setup` |

## Pending

- First full run (2026-12-17, Opus 5.5): 44/48 passed. All failures were
  tests needing two skills (B06, B19, B30, B43): only one loaded, likely
  because skill bodies were still stubs. Rerun the nine two-skill tests
  with `--repeat 3` once skills have content:
  `scripts/run-boundary-evals.py B06 B09 B16 B19 B25 B30 B40 B43 B45 --repeat 3`
- Rerun 2026-12-20 (`--repeat 3`, plus B52): 15/30. Pass 3/3: B09, B16,
  B45, B52 (baboon + vervet, the only pair with two finished skills).
  B25 2/3, B06 1/3. Fail 0/3, always only the first skill: B19
  (phase-type-coalescent, not demographic-inference), B30 (arg-inference,
  not coalescent-theory), B40 (sperm-chromatin, not
  meiosis-spermatogenesis), B43 (sex-chromosome-evolution, not
  meiosis-spermatogenesis). The method and biology skills are still
  scaffolds (8–12 TODOs each), so the condition above is not met yet.
  Once they have content, either rerun, or decide per test whether one
  skill is enough (then mark it "any") or add a "use together with"
  line to the descriptions.
