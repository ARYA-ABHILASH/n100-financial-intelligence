import pandas as pd
from pathlib import Path

INPUT = Path("output/ratios/final_kpi_table.csv")
OUTPUT = Path("output/ratios/final_kpi_table_clean.csv")

df = pd.read_csv(INPUT)

print("=" * 60)
print("Before Cleaning")
print("=" * 60)
print("Rows :", len(df))

df = (
    df.sort_values(["company_id", "year"])
      .drop_duplicates(
          subset=["company_id", "year"],
          keep="first"
      )
)

print("\nAfter Cleaning")
print("=" * 60)
print("Rows :", len(df))

df.to_csv(OUTPUT, index=False)

print("\nSaved to:")
print(OUTPUT)