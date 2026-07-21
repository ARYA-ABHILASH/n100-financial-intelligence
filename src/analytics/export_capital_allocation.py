import pandas as pd
from pathlib import Path

INPUT = Path("output/analytics/financial_analytics.csv")
OUTPUT = Path("output/capital_allocation.csv")

df = pd.read_csv(INPUT)

capital = df[
    [
        "company_id",
        "year",
        "operating_activity",
        "investing_activity",
        "financing_activity",
        "capital_pattern"
    ]
].copy()


capital["cfo_sign"] = capital["operating_activity"].apply(
    lambda x: "+" if x >= 0 else "-"
)

capital["cfi_sign"] = capital["investing_activity"].apply(
    lambda x: "+" if x >= 0 else "-"
)

capital["cff_sign"] = capital["financing_activity"].apply(
    lambda x: "+" if x >= 0 else "-"
)

capital.rename(
    columns={
        "capital_pattern": "pattern_label"
    },
    inplace=True
)

capital = capital[
    [
        "company_id",
        "year",
        "cfo_sign",
        "cfi_sign",
        "cff_sign",
        "pattern_label"
    ]
]

capital.to_csv(
    OUTPUT,
    index=False
)

print("=" * 70)
print("Capital Allocation File Generated")
print("=" * 70)
print(f"Rows : {len(capital)}")
print(OUTPUT)