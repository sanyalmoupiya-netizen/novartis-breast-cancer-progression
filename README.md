# Novartis Breast Cancer Progression Prediction

Reproducible machine-learning and survival-analysis experiments for the Kaggle competition **[Novartis - Breast Cancer Progression Prediction](https://www.kaggle.com/competitions/novartis-breastcancer)**.

> Research project, not a clinical decision-support tool. Predictions are for competition experimentation only and must not be used for patient care.

## Competition task

The task is to rank patients by relative risk of earlier disease worsening using early clinical records. This is a **survival-analysis / risk-ranking** problem, not ordinary benign-versus-malignant classification.

The competition score is a weighted concordance index computed separately across the two `STUDYTYPE` strata (equal weighting). Read the official [evaluation description](https://www.kaggle.com/competitions/novartis-breastcancer/overview/evaluation) and [rules](https://www.kaggle.com/competitions/novartis-breastcancer/rules) before modelling or sharing derived artifacts.

## Project status

This repository is an initial, data-agnostic scaffold. The exact input schema must be confirmed from the competition's Data tab before implementing target construction or feature aggregation. No competition data, patient rows, patient identifiers, or private artifacts belong in this repository.

## Repository layout

- `notebooks/`: exploration and experiment notebooks
- `src/`: reusable data loading, validation, preprocessing, metrics, and modelling code
- `configs/`: local configuration (never commit private paths or secrets)
- `experiments/`: experiment log and findings
- `tests/`: unit tests

## Quick start

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Download the data through Kaggle after accepting the competition rules. Keep it outside Git history, for example under `data/raw/` (ignored by Git).

Inspect the actual files and schema before running any model. The starter scripts intentionally do not guess the target columns. Run the metadata-only audit with `python -m src.inspect_data --data-dir data`; it prints table shapes, columns, dtypes, and missingness, not patient-level rows.

## Planned workflow

1. Inspect file inventory, keys, time fields, event indicator, censoring, and study strata.
2. Build patient-level tables using only information permitted by the competition (early clinical records).
3. Define a leakage-safe validation scheme that respects patient identity and the evaluation strata.
4. Establish simple survival baselines (Kaplan-Meier for descriptive analysis; Cox model for risk ranking).
5. Compare tree-based survival/ranking approaches and feature-engineering variants.
6. Evaluate using the official weighted concordance metric and create a submission matching the sample submission exactly.
7. Record each experiment, seed, validation split, features, and score.

## Tests\n\nRun the unit tests from the repository root with `pytest -q`. These tests cover metric direction, equal weighting across strata, and patient-ID uniqueness checks; they do not replace validation against the competition's official scoring implementation.\n\n## Reproducibility

- Fix and record random seeds.
- Keep validation predictions separate from training targets.
- Never use test outcomes or future information to build features.
- Do not tune repeatedly against the public leaderboard.
- Record package versions and all data transformations.

## Data and privacy

Competition data is not included. Do not commit patient-level data, identifiers, credentials, Kaggle API tokens, generated patient-level predictions, or any artifacts prohibited by the competition rules. Review Kaggle's current terms and rules.

## Disclaimer

This is an educational Kaggle project, not medical advice or a validated clinical model.
