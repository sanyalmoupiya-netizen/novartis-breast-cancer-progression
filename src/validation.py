"""Validation utilities. Choose split strategy only after confirming patient/table structure."""
from sklearn.model_selection import KFold

def make_kfold(n_splits: int = 5, random_state: int = 42):
    """Baseline KFold splitter; NOT automatically suitable for repeated patient records."""
    return KFold(n_splits=n_splits, shuffle=True, random_state=random_state)

def assert_unique_patient_rows(frame, patient_id_col: str) -> None:
    """Guard against accidental row-level splitting when one row per patient is expected."""
    if patient_id_col not in frame.columns:
        raise KeyError(f"Missing patient ID column: {patient_id_col}")
    if frame[patient_id_col].duplicated().any():
        raise ValueError(
            "Repeated patient IDs found. Aggregate to patient level or use a "
            "patient-grouped validation strategy before fitting."
        )
