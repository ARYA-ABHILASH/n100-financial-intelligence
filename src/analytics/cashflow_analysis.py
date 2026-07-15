import pandas as pd
from pathlib import Path
import numpy as np

# ----------------------------------------------------
# Paths
# ----------------------------------------------------
DATA = Path("output/ratios")
OUTPUT = Path("output/trends")

OUTPUT.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------
# Load Data
# ----------------------------------------------------
df = pd.read_csv(DATA / "final_kpi_table.csv")

# Remove duplicate company-year records
df = df.drop_duplicates(subset=["company_id", "year"])

# Convert year for sorting
def extract_year(value):
    try:
        return int(str(value).split()[-1])
    except:
        return None

df["year_num"] = df["year"].apply(extract_year)

df = df.sort_values(["company_id", "year_num"])

# ----------------------------------------------------
# Cash Flow Growth
# ----------------------------------------------------
df["cashflow_growth_%"] = (
    df.groupby("company_id")["net_cash_flow"]
      .pct_change() * 100
)

df["cashflow_growth_%"] = (
    df["cashflow_growth_%"]
    .replace([np.inf, -np.inf], np.nan)
)

# ----------------------------------------------------
# Cash Flow Trend
# ----------------------------------------------------
def classify_cashflow(value):
    if pd.isna(value):
        return "New"
    elif value >= 20:
        return "Strong"
    elif value >= 0:
        return "Improving"
    else:
        return "Weak"

df["cashflow_trend"] = df["cashflow_growth_%"].apply(classify_cashflow)

# ----------------------------------------------------
# Save
# ----------------------------------------------------
columns = [
    "company_id",
    "year",
    "net_cash_flow",
    "cashflow_growth_%",
    "cashflow_trend"
]

df[columns].to_csv(
    OUTPUT / "cashflow_trends.csv",
    index=False
)

print("=" * 60)
print("Cash Flow Trend Analysis Completed")
print("=" * 60)
print(f"Companies : {df['company_id'].nunique()}")
print(f"Records   : {len(df)}")
print("=" * 60)

print(df[columns].head(20))