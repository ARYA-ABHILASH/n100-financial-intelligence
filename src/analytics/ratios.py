import pandas as pd
from pathlib import Path

# --------------------------------------------
# Paths
# --------------------------------------------

INPUT = Path("output/ratios/final_kpi_table_clean.csv")
OUTPUT = Path("output/analytics")

OUTPUT.mkdir(parents=True, exist_ok=True)

# --------------------------------------------
# Load Data
# --------------------------------------------

df = pd.read_csv(INPUT)

# --------------------------------------------
# Net Profit Margin
# --------------------------------------------

df["net_profit_margin_pct"] = (
    df["net_profit"] /
    df["sales"]
) * 100

df.loc[df["sales"] <= 0, "net_profit_margin_pct"] = None

# --------------------------------------------
# Operating Profit Margin
# --------------------------------------------

df["operating_profit_margin_pct"] = (
    df["operating_profit"] /
    df["sales"]
) * 100

df.loc[df["sales"] <= 0, "operating_profit_margin_pct"] = None

# --------------------------------------------
# ROE
# --------------------------------------------

equity = (
    df["equity_capital"] +
    df["reserves"]
)

df["return_on_equity_pct"] = (
    df["net_profit"] /
    equity
) * 100

df.loc[equity <= 0, "return_on_equity_pct"] = None

# --------------------------------------------
# ROCE
# --------------------------------------------

capital = (
    df["equity_capital"] +
    df["reserves"] +
    df["borrowings"]
)

ebit = (
    df["operating_profit"] +
    df["other_income"]
)

df["return_on_capital_employed_pct"] = (
    ebit /
    capital
) * 100

df.loc[capital <= 0,
       "return_on_capital_employed_pct"] = None

# --------------------------------------------
# ROA
# --------------------------------------------

df["return_on_assets_pct"] = (
    df["net_profit"] /
    df["total_assets"]
) * 100

df.loc[df["total_assets"] <= 0,
       "return_on_assets_pct"] = None

# --------------------------------------------
# OPM Cross Check
# --------------------------------------------

df["opm_difference"] = abs(
    df["operating_profit_margin_pct"] -
    df["opm_percentage"]
)

df["opm_warning"] = (
    df["opm_difference"] > 1
)

# --------------------------------------------
# Profitability Score
# --------------------------------------------

score = []

for _, row in df.iterrows():

    s = 0

    if pd.notna(row["net_profit_margin_pct"]):
        if row["net_profit_margin_pct"] >= 20:
            s += 25
        elif row["net_profit_margin_pct"] >= 10:
            s += 18
        elif row["net_profit_margin_pct"] >= 5:
            s += 10

    if pd.notna(row["return_on_equity_pct"]):
        if row["return_on_equity_pct"] >= 20:
            s += 25
        elif row["return_on_equity_pct"] >= 15:
            s += 18
        elif row["return_on_equity_pct"] >= 10:
            s += 10

    if pd.notna(row["return_on_capital_employed_pct"]):
        if row["return_on_capital_employed_pct"] >= 20:
            s += 25
        elif row["return_on_capital_employed_pct"] >= 15:
            s += 18
        elif row["return_on_capital_employed_pct"] >= 10:
            s += 10

    if pd.notna(row["return_on_assets_pct"]):
        if row["return_on_assets_pct"] >= 10:
            s += 25
        elif row["return_on_assets_pct"] >= 5:
            s += 18
        elif row["return_on_assets_pct"] >= 2:
            s += 10

    score.append(s)

df["profitability_score"] = score

# --------------------------------------------
# Grade
# --------------------------------------------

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

df["profitability_grade"] = (
    df["profitability_score"]
    .apply(grade)
)

# --------------------------------------------
# Save
# --------------------------------------------

df.to_csv(
    OUTPUT / "profitability_ratios.csv",
    index=False
)

print("=" * 65)
print("Profitability Ratio Engine Completed Successfully")
print("=" * 65)

print("Companies :", df["company_id"].nunique())
print("Rows      :", len(df))
print("=" * 65)

print(
    df[
        [
            "company_id",
            "year",
            "net_profit_margin_pct",
            "return_on_equity_pct",
            "return_on_capital_employed_pct",
            "return_on_assets_pct",
            "profitability_score",
            "profitability_grade"
        ]
    ].head(20)
)