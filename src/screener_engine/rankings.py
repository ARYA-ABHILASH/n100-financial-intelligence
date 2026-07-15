import pandas as pd
from pathlib import Path

DATA = Path("output/ratios")
OUTPUT = Path("output/rankings")

OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA / "final_kpi_table.csv")

# Keep latest year for each company
latest = (
    df.sort_values("year")
      .groupby("company_id")
      .tail(1)
      .copy()
)

latest["ROE Rank"] = latest["roe_calculated"].rank(
    ascending=False,
    method="dense"
)

latest["ROCE Rank"] = latest["roce_calculated"].rank(
    ascending=False,
    method="dense"
)

latest["Health Rank"] = latest["health_score"].rank(
    ascending=False,
    method="dense"
)

latest["Sales Growth Rank"] = latest["sales_growth_%"].rank(
    ascending=False,
    method="dense"
)

latest = latest.sort_values("Health Rank")

latest.to_csv(
    OUTPUT / "company_rankings.csv",
    index=False
)

print("="*60)
print("Company Rankings Generated Successfully")
print("="*60)
print(f"Companies Ranked : {len(latest)}")
print("Saved to output/rankings/company_rankings.csv")