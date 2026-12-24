# Notebook workflow

Keep notebooks focused and move reusable logic into `src/`.

Suggested sequence:

1. **01_data_audit.ipynb** — inspect the downloaded file inventory, table shapes, columns, dtypes, missingness, key uniqueness, and relationships between tables. Do not print patient-level rows into committed outputs.
2. **02_target_and_cohort.ipynb** — document the official event definition, time origin, censoring rules, study strata, and permitted prediction time point. Do not infer these from column names alone.
3. **03_patient_level_features.ipynb** — construct features using only information available at the allowed prediction time. Keep patient-level aggregation and leakage checks explicit.
4. **04_validation_and_baselines.ipynb** — create patient-disjoint validation folds, then evaluate simple baselines using the official metric implementation.
5. **05_model_comparison.ipynb** — compare Cox, regularized linear, and tree-based survival/ranking approaches under identical folds.

## Notebook hygiene

- Restart and run all cells before recording a result.
- Set and record random seeds.
- Keep raw competition files outside Git; the repository ignores `data/`.
- Clear outputs containing patient-level data before committing notebooks.
- Never commit patient identifiers, patient-level predictions, private competition data, or credentials.
- Record experiment details in [the experiment log](../experiments/experiment_log.md).
