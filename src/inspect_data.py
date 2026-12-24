"""Local schema audit for downloaded competition tables.

Prints metadata (file names, shapes, columns, dtypes, and missingness), not
patient-level records. Run locally; never commit private data or raw outputs.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from src.data_loader import list_data_files, read_table


def inspect_data(data_dir: str | Path = "data") -> None:
    files = list_data_files(data_dir)
    if not files:
        raise FileNotFoundError(f"No CSV/Parquet files found under {data_dir!s}")

    for path in files:
        frame = read_table(path)
        print(f"\n## {path}  shape={frame.shape}")
        print("Columns and dtypes:")
        for column, dtype in frame.dtypes.items():
            print(f"  - {column}: {dtype}")
        missing = frame.isna().mean().sort_values(ascending=False)
        if missing.empty:
            continue
        print("Missingness (fraction):")
        for column, fraction in missing.items():
            print(f"  - {column}: {fraction:.3f}")
        print(f"Duplicate full rows: {int(frame.duplicated().sum())}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", default="data", help="Directory containing local CSV/Parquet files")
    args = parser.parse_args()
    inspect_data(args.data_dir)


if __name__ == "__main__":
    main()
