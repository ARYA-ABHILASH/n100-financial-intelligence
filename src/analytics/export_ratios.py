import pandas as pd
from pathlib import Path

OUTPUT = Path("output/ratios")

financial = pd.read_csv(OUTPUT / "financial_ratios_engine.csv")
growth = pd.read_csv(OUTPUT / "growth_metrics.csv")
health = pd.read_csv(OUTPUT / "health_score.csv")

final = financial.merge(
    growth,
    on=["company_id", "year"],
    how="left"
)

final = final.merge(
    health,
    on=["company_id", "year"],
    how="left"
)

final.to_csv(
    OUTPUT / "final_kpi_table.csv",
    index=False
)

print("=" * 60)
print("Final KPI Table Generated Successfully")
print("=" * 60)
print("Rows:", len(final))
print("Saved as:", OUTPUT / "final_kpi_table.csv")