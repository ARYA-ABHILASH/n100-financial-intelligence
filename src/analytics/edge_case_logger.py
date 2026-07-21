import pandas as pd
from pathlib import Path

INPUT = Path("output/analytics/financial_analytics.csv")
OUTPUT = Path("output/ratio_edge_cases.log")

df = pd.read_csv(INPUT)

issues = []

# -------------------------------
# Negative Equity
# -------------------------------

negative_equity = df[
    (df["equity_capital"] + df["reserves"]) <= 0
]

for _, row in negative_equity.iterrows():
    issues.append(
        f"{row['company_id']} | {row['year']} | Negative Equity"
    )

# -------------------------------
# High Debt
# -------------------------------

if "debt_equity" in df.columns:

    high_debt = df[df["debt_equity"] > 5]

    for _, row in high_debt.iterrows():
        issues.append(
            f"{row['company_id']} | {row['year']} | High Debt to Equity ({row['debt_equity']:.2f})"
        )

# -------------------------------
# Negative Profit
# -------------------------------

loss = df[df["net_profit"] < 0]

for _, row in loss.iterrows():
    issues.append(
        f"{row['company_id']} | {row['year']} | Loss Making Company"
    )

# -------------------------------
# Poor Interest Coverage
# -------------------------------

if "interest_coverage" in df.columns:

    icr = df[
        (df["interest_coverage"] < 1.5)
        &
        (df["interest_coverage"].notna())
    ]

    for _, row in icr.iterrows():
        issues.append(
            f"{row['company_id']} | {row['year']} | Low Interest Coverage ({row['interest_coverage']:.2f})"
        )

# -------------------------------
# Write Log
# -------------------------------

with open(OUTPUT, "w", encoding="utf-8") as f:

    f.write("=" * 60 + "\n")
    f.write("N100 Financial Ratio Edge Case Report\n")
    f.write("=" * 60 + "\n\n")

    for item in issues:
        f.write(item + "\n")

print("=" * 60)
print("Edge Case Log Generated")
print("=" * 60)
print(f"Total Issues : {len(issues)}")
print(OUTPUT)