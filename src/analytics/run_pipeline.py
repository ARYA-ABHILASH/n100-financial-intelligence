import pandas as pd
from pathlib import Path

from leverage import run as leverage_run
from growth import run as growth_run
from cashflow import run as cashflow_run
from scoring import run as scoring_run

# ==========================================================
# PATHS
# ==========================================================

INPUT = Path("output/ratios/final_kpi_table_clean.csv")
OUTPUT = Path("output/analytics")

OUTPUT.mkdir(parents=True, exist_ok=True)

# ==========================================================
# CHECK INPUT
# ==========================================================

if not INPUT.exists():
    raise FileNotFoundError(f"Input file not found:\n{INPUT}")

# ==========================================================
# LOAD DATA
# ==========================================================

print("=" * 75)
print(" N100 FINANCIAL INTELLIGENCE PLATFORM ")
print("=" * 75)

print("\nLoading Dataset...\n")

df = pd.read_csv(INPUT)

print(f"Companies Loaded : {df['company_id'].nunique()}")
print(f"Rows Loaded      : {len(df)}")

# ==========================================================
# MODULE 1 : LEVERAGE ENGINE
# ==========================================================

print("\n[1/4] Running Leverage Engine...")
df = leverage_run(df)

print("✓ Leverage Engine Completed")

# ==========================================================
# MODULE 2 : GROWTH ENGINE
# ==========================================================

print("\n[2/4] Running Growth Engine...")
df = growth_run(df)

print("✓ Growth Engine Completed")

# ==========================================================
# MODULE 3 : CASHFLOW ENGINE
# ==========================================================

print("\n[3/4] Running Cash Flow Engine...")
df = cashflow_run(df)

print("✓ Cash Flow Engine Completed")

# ==========================================================
# MODULE 4 : INVESTMENT SCORING
# ==========================================================

print("\n[4/4] Running Investment Scoring Engine...")
df = scoring_run(df)

print("✓ Investment Scoring Completed")

# ==========================================================
# SAVE DATASET
# ==========================================================

analytics_file = OUTPUT / "financial_analytics.csv"

df.to_csv(
    analytics_file,
    index=False
)

# ==========================================================
# TOP 10 COMPANIES
# ==========================================================

top10 = (
    df.sort_values(
        "investment_score",
        ascending=False
    )
    .drop_duplicates("company_id")
    .head(10)
)

top10_file = OUTPUT / "top10_companies.csv"

top10.to_csv(
    top10_file,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("\n")
print("=" * 75)
print(" PIPELINE COMPLETED SUCCESSFULLY ")
print("=" * 75)

print(f"Companies Processed : {df['company_id'].nunique()}")
print(f"Rows Processed      : {len(df)}")

print("\nGenerated Files")
print("-" * 75)

print(analytics_file)
print(top10_file)

print("\nTop 10 Investment Opportunities")
print("-" * 75)

print(
    top10[
        [
            "company_id",
            "investment_score",
            "recommendation"
        ]
    ]
)

print("\nAnalytics Preview")
print("-" * 75)

preview_columns = [
    "company_id",
    "year"
]

optional_columns = [
    "profitability_score",
    "growth_score",
    "cashflow_score",
    "financial_risk_score",
    "investment_score",
    "recommendation"
]

for col in optional_columns:
    if col in df.columns:
        preview_columns.append(col)

print(
    df[
        preview_columns
    ].head(20)
)

print("\n")
print("=" * 75)
print(" N100 Financial Intelligence Pipeline Finished ")
print("=" * 75)