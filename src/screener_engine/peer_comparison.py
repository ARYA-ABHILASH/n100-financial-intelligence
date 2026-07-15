import pandas as pd
from pathlib import Path

DATA = Path("output/rankings")
SECTOR = Path("data/processed")
OUTPUT = Path("output/sector")

OUTPUT.mkdir(parents=True, exist_ok=True)

# Load files
rankings = pd.read_csv(DATA / "company_rankings.csv")
sectors = pd.read_csv(SECTOR / "sectors.csv")

# Merge sector information
df = rankings.merge(
    sectors[["company_id", "broad_sector"]],
    on="company_id",
    how="left"
)

# Rank companies within each sector
df["Sector Rank"] = (
    df.groupby("broad_sector")["health_score"]
      .rank(method="dense", ascending=False)
)

# Best company in each sector
best = (
    df.sort_values(["broad_sector", "Sector Rank"])
      .groupby("broad_sector")
      .head(1)
)

best.to_csv(
    OUTPUT / "sector_top_companies.csv",
    index=False
)

df.to_csv(
    OUTPUT / "peer_comparison.csv",
    index=False
)

print("=" * 60)
print("Peer Comparison Generated Successfully")
print("=" * 60)
print("Companies :", len(df))
print("Sectors   :", df["broad_sector"].nunique())