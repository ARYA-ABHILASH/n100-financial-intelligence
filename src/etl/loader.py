import pandas as pd
from pathlib import Path
from normaliser import (
    clean_column_names,
    remove_duplicates,
    fill_missing,
    convert_numeric
)

# Folder paths
RAW_DATA = Path("data/raw")
PROCESSED_DATA = Path("data/processed")

# Create processed folder if it doesn't exist
PROCESSED_DATA.mkdir(parents=True, exist_ok=True)

# Get all Excel files
excel_files = list(RAW_DATA.glob("*.xlsx"))

print("=" * 60)
print("N100 Financial Intelligence ETL Pipeline")
print("=" * 60)

for file in excel_files:
    try:
        # Read Excel (actual headers are in row 2 -> header=1)
        df = pd.read_excel(file, header=1)

        # Data cleaning
        df = clean_column_names(df)
        df = remove_duplicates(df)
        df = fill_missing(df)
        df = convert_numeric(df)

        # Save as CSV
        output_file = PROCESSED_DATA / file.with_suffix(".csv").name
        df.to_csv(output_file, index=False)

        print(f"✓ {file.name:<30} -> {output_file.name}")

    except Exception as e:
        print(f"✗ Error processing {file.name}: {e}")

print("=" * 60)
print("ETL Completed Successfully!")
print("=" * 60)