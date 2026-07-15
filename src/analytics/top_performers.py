import pandas as pd
from pathlib import Path

DATA = Path("output/ratios")
OUTPUT = Path("output/trends")

OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA / "final_kpi_table.csv")

df = df.drop_duplicates(subset=["company_id", "year"])

latest = (
    df.sort_values("year")
      .groupby("company_id")
      .tail(1)
)

top = latest.sort_values(
    "health_score",
    ascending=False
).head(20)

top.to_csv(
    OUTPUT / "top_performers.csv",
    index=False
)

print("=" * 60)
print("Top Performers Generated")
print("=" * 60)
print(top[[
    "company_id",
    "health_score",
    "roe_calculated",
    "roce_calculated"
]])