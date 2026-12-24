# Experiment log

| ID | Date | Data version | Features | Validation | Model | Metric | Notes |
|---|---|---|---|---|---|---:|---|
| E000 | 2026-12-25 | Pending schema inspection | — | — | — | — | Repository scaffold created |

## Rules for every experiment

- Record the exact feature set and data cut-off.
- Record patient-level split strategy and random seed.
- Save out-of-fold predictions locally (never commit patient-level predictions).
- Compare against the same validation protocol.
- Note failed experiments and negative results, not just leaderboard improvements.
