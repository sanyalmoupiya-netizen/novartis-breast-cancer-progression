"""Training entry point placeholder.

Do not fit a model until the competition schema, event/censoring encoding,
patient-level aggregation, and validation design have been reviewed.
"""
from src.data_loader import describe_inventory

def main():
    inventory = describe_inventory("data")
    if not inventory:
        raise RuntimeError("No CSV/Parquet files found under data/. Add competition data locally.")
    print("Found data files:")
    for item in inventory:
        print(f"- {item['path']} ({item['size_bytes']:,} bytes)")
    print("\nNext: inspect the files and confirm the competition schema before modelling.")

if __name__ == "__main__":
    main()
