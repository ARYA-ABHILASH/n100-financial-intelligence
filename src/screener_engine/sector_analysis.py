import pandas as pd
from pathlib import Path

DATA = Path("output/sector")
OUTPUT = Path("output/sector")

df = pd.read_csv(DATA / "peer_comparison.csv")

summary = (
    df.groupby("broad_sector")
      .agg(
          Companies=("company_id", "count"),
          Avg_Health=("health_score", "mean"),
          Avg_ROE=("roe_calculated", "mean"),
          Avg_ROCE=("roce_calculated", "mean"),
          Avg_Sales_Growth=("sales_growth_%", "mean"),
      )
      .round(2)
      .reset_index()
)

summary = summary.sort_values(
    "Avg_Health",
    ascending=False
)

summary.to_csv(
    OUTPUT / "sector_summary.csv",
    index=False
)

print("=" * 60)
print("Sector Analytics Generated")
print("=" * 60)
print(summary)