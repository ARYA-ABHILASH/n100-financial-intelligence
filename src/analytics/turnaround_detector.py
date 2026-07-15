import pandas as pd
from pathlib import Path

# ----------------------------------------
# Paths
# ----------------------------------------
DATA = Path("output/ratios")
OUTPUT = Path("output/trends")

OUTPUT.mkdir(parents=True, exist_ok=True)

# ----------------------------------------
# Load Data
# ----------------------------------------
df = pd.read_csv(DATA / "final_kpi_table.csv")

# Remove duplicate records
df = df.drop_duplicates(subset=["company_id", "year"])

# Extract year
def extract_year(x):
    try:
        return int(str(x).split()[-1])
    except:
        return None

df["year_num"] = df["year"].apply(extract_year)

df = df.sort_values(["company_id", "year_num"])

# ----------------------------------------
# Detect Turnaround
# ----------------------------------------
turnarounds = []

for company, grp in df.groupby("company_id"):

    grp = grp.sort_values("year_num")

    if len(grp) < 2:
        continue

    first = grp.iloc[0]["net_profit"]
    last = grp.iloc[-1]["net_profit"]

    if first < 0 and last > 0:

        turnarounds.append({
            "company_id": company,
            "first_profit": first,
            "latest_profit": last,
            "status": "Turnaround"
        })

turn_df = pd.DataFrame(turnarounds)

turn_df.to_csv(
    OUTPUT / "turnaround_companies.csv",
    index=False
)

print("=" * 60)
print("Turnaround Detection Completed")
print("=" * 60)
print("Companies Found :", len(turn_df))
print(turn_df.head(20))