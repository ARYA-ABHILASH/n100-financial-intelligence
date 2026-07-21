import pandas as pd
from pathlib import Path

# ==========================================================
# Paths
# ==========================================================

INPUT = Path("output/ratios/final_kpi_table_clean.csv")
OUTPUT = Path("output/analytics")

OUTPUT.mkdir(parents=True, exist_ok=True)

# ==========================================================
# Load
# ==========================================================

df = pd.read_csv(INPUT)

# ==========================================================
# Debt to Equity
# ==========================================================

equity = df["equity_capital"] + df["reserves"]

df["debt_to_equity"] = df["borrowings"] / equity

df.loc[df["borrowings"] == 0, "debt_to_equity"] = 0
df.loc[equity <= 0, "debt_to_equity"] = None

# ==========================================================
# Interest Coverage Ratio
# ==========================================================

ebit = df["operating_profit"] + df["other_income"]

df["interest_coverage"] = ebit / df["interest"]

df.loc[df["interest"] == 0, "interest_coverage"] = None

df["icr_label"] = df["interest_coverage"].apply(
    lambda x: "Debt Free" if pd.isna(x) else ""
)

# ==========================================================
# Net Debt
# ==========================================================

df["net_debt"] = df["borrowings"] - df["investments"]

# ==========================================================
# Asset Turnover
# ==========================================================

df["asset_turnover"] = df["sales"] / df["total_assets"]

df.loc[df["total_assets"] <= 0, "asset_turnover"] = None

# ==========================================================
# High Leverage Flag
# ==========================================================

df["high_leverage_flag"] = (
    df["debt_to_equity"] > 5
)

# ==========================================================
# Interest Coverage Warning
# ==========================================================

df["icr_warning"] = (
    (df["interest_coverage"] < 1.5)
)

# ==========================================================
# Financial Risk Score
# ==========================================================

scores = []

for _, row in df.iterrows():

    score = 100

    # Debt to Equity

    if pd.notna(row["debt_to_equity"]):

        if row["debt_to_equity"] > 5:
            score -= 45

        elif row["debt_to_equity"] > 2:
            score -= 25

        elif row["debt_to_equity"] > 1:
            score -= 10

    # Interest Coverage

    if pd.notna(row["interest_coverage"]):

        if row["interest_coverage"] < 1:
            score -= 40

        elif row["interest_coverage"] < 2:
            score -= 20

        elif row["interest_coverage"] < 5:
            score -= 10

    # Asset Turnover

    if pd.notna(row["asset_turnover"]):

        if row["asset_turnover"] < 0.5:
            score -= 20

        elif row["asset_turnover"] < 1:
            score -= 10

    score = max(score, 0)

    scores.append(score)

df["financial_risk_score"] = scores

# ==========================================================
# Grade
# ==========================================================

def grade(x):

    if x >= 90:
        return "A+"

    elif x >= 75:
        return "A"

    elif x >= 60:
        return "B"

    elif x >= 40:
        return "C"

    return "D"

df["risk_grade"] = df["financial_risk_score"].apply(grade)

# ==========================================================
# Save
# ==========================================================

df.to_csv(
    OUTPUT / "leverage_analysis.csv",
    index=False
)

print("=" * 65)
print("Leverage & Efficiency Engine Completed")
print("=" * 65)

print("Companies :", df["company_id"].nunique())
print("Rows      :", len(df))
print("=" * 65)

print(
    df[
        [
            "company_id",
            "year",
            "debt_to_equity",
            "interest_coverage",
            "asset_turnover",
            "financial_risk_score",
            "risk_grade",
        ]
    ].head(20)
)