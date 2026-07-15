import pandas as pd
from pathlib import Path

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

# ----------------------------------------------------
# Remove duplicate company-year records
# ----------------------------------------------------
df = df.drop_duplicates(subset=["company_id", "year"])

# ----------------------------------------------------
# Convert year for proper sorting
# ----------------------------------------------------
def extract_year(value):
    try:
        return int(str(value).split()[-1])
    except:
        return None

df["year_num"] = df["year"].apply(extract_year)

# ----------------------------------------------------
# Sort records
# ----------------------------------------------------
df = df.sort_values(["company_id", "year_num"])

# ----------------------------------------------------
# Calculate Year-over-Year Sales Growth
# ----------------------------------------------------
df["sales_growth_%"] = (
    df.groupby("company_id")["sales"]
      .pct_change() * 100
)

# ----------------------------------------------------
# Trend Classification
# ----------------------------------------------------
def classify_growth(growth):
    if pd.isna(growth):
        return "New"
    elif growth >= 20:
        return "High Growth"
    elif growth >= 10:
        return "Growing"
    elif growth >= 0:
        return "Stable"
    else:
        return "Declining"

df["trend"] = df["sales_growth_%"].apply(classify_growth)

# ----------------------------------------------------
# Save Output
# ----------------------------------------------------
output_columns = [
    "company_id",
    "year",
    "sales",
    "sales_growth_%",
    "trend"
]

df[output_columns].to_csv(
    OUTPUT / "revenue_trends.csv",
    index=False
)

# ----------------------------------------------------
# Display Results
# ----------------------------------------------------
print("=" * 60)
print("Revenue Trend Analysis Completed Successfully")
print("=" * 60)
print(f"Companies Analysed : {df['company_id'].nunique()}")
print(f"Records Processed  : {len(df)}")
print("=" * 60)

print(df[output_columns].head(20))