import pandas as pd
from pathlib import Path
import numpy as np

# ----------------------------------------
# Paths
# ----------------------------------------
DATA = Path("output/ratios")
OUTPUT = Path("output/trends")

OUTPUT.mkdir(parents=True, exist_ok=True)

# ----------------------------------------
# Load data
# ----------------------------------------
df = pd.read_csv(DATA / "final_kpi_table.csv")

# Remove duplicate company-year records
df = df.drop_duplicates(subset=["company_id", "year"])

# Extract numeric year
def extract_year(x):
    try:
        return int(str(x).split()[-1])
    except:
        return None

df["year_num"] = df["year"].apply(extract_year)

df = df.sort_values(["company_id", "year_num"])

# ----------------------------------------
# CAGR Function
# ----------------------------------------
def calculate_cagr(group):

    group = group.sort_values("year_num")

    if len(group) < 2:
        return None

    start = group.iloc[0]["sales"]
    end = group.iloc[-1]["sales"]

    years = group.iloc[-1]["year_num"] - group.iloc[0]["year_num"]

    if start <= 0 or years <= 0:
        return None

    cagr = ((end / start) ** (1 / years) - 1) * 100

    return round(cagr, 2)

# ----------------------------------------
# Calculate Company CAGR
# ----------------------------------------
results = []

for company, grp in df.groupby("company_id"):

    results.append({

        "company_id": company,

        "start_year": grp["year_num"].min(),

        "end_year": grp["year_num"].max(),

        "sales_cagr_%": calculate_cagr(grp)

    })

cagr_df = pd.DataFrame(results)

# ----------------------------------------
# Save
# ----------------------------------------
cagr_df.to_csv(
    OUTPUT / "cagr_table.csv",
    index=False
)

print("=" * 60)
print("CAGR Engine Completed")
print("=" * 60)
print(cagr_df.head(20))