import pandas as pd
from pathlib import Path

INPUT = Path("output/analytics/financial_analytics.csv")

df = pd.read_csv(INPUT)

print("=" * 70)
print("FINANCIAL KPI VALIDATION")
print("=" * 70)

print(f"Rows                : {len(df)}")
print(f"Companies           : {df['company_id'].nunique()}")

required_columns = [
    "profitability_score",
    "growth_score",
    "cashflow_score",
    "financial_risk_score",
    "investment_score",
    "recommendation"
]

print("\nColumn Validation")
print("-" * 70)

for col in required_columns:

    if col in df.columns:
        missing = df[col].isna().sum()
        print(f"{col:30} OK   Missing : {missing}")

    else:
        print(f"{col:30} MISSING")

print("\nInvestment Score Range")
print("-" * 70)

print(df["investment_score"].describe())

print("\nRecommendation Count")
print("-" * 70)

print(df["recommendation"].value_counts())

print("\nFinancial Risk Grade")
print("-" * 70)

if "risk_grade" in df.columns:
    print(df["risk_grade"].value_counts())

print("\nGrowth Grade")
print("-" * 70)

if "growth_grade" in df.columns:
    print(df["growth_grade"].value_counts())

print("\nValidation Completed Successfully")
print("=" * 70)