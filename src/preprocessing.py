"""Schema-agnostic preprocessing primitives; extend only after inspecting data."""
import pandas as pd

def missingness_table(frame: pd.DataFrame) -> pd.DataFrame:
    out = frame.isna().mean().rename("missing_fraction").to_frame()
    out["missing_count"] = frame.isna().sum()
    return out.sort_values("missing_fraction", ascending=False)

def numeric_summary(frame: pd.DataFrame) -> pd.DataFrame:
    return frame.select_dtypes(include="number").describe().T
