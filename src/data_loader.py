"""Small, explicit data-loading helpers. Does not assume competition filenames.""" 
from pathlib import Path
import pandas as pd

def list_data_files(data_dir: str | Path = "data") -> list[Path]:
    """List CSV/Parquet files under data_dir without reading patient data into logs."""
    root = Path(data_dir)
    if not root.exists():
        raise FileNotFoundError(
            f"{root} does not exist. Download the competition files from Kaggle "
            "and place them under data/raw/ (this directory is git-ignored)."
        )
    return sorted([*root.rglob("*.csv"), *root.rglob("*.parquet")])

def read_table(path: str | Path) -> pd.DataFrame:
    """Read a CSV or Parquet table."""
    path = Path(path)
    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)
    if path.suffix.lower() in {".parquet", ".pq"}:
        return pd.read_parquet(path)
    raise ValueError(f"Unsupported file type: {path.suffix}")

def describe_inventory(data_dir: str | Path = "data") -> list[dict]:
    """Return filenames and sizes only; avoids exposing row-level data."""
    files = list_data_files(data_dir)
    return [{"path": str(p), "size_bytes": p.stat().st_size} for p in files]
