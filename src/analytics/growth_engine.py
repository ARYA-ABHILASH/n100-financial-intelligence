import pandas as pd
from pathlib import Path

DATA = Path("data/processed")
OUTPUT = Path("output/ratios")
OUTPUT.mkdir(parents=True, exist_ok=True)

pl = pd.read_csv(DATA / "profitandloss.csv")

# Sort data
pl = pl.sort_values(["company_id", "year"])

# Revenue Growth
pl["sales_growth_%"] = (
    pl.groupby("company_id")["sales"]
      .pct_change() * 100
)

# Net Profit Growth
pl["profit_growth_%"] = (
    pl.groupby("company_id")["net_profit"]
      .pct_change() * 100
)

# EPS Growth
pl["eps_growth_%"] = (
    pl.groupby("company_id")["eps"]
      .pct_change() * 100
)

growth = pl[
    [
        "company_id",
        "year",
        "sales_growth_%",
        "profit_growth_%",
        "eps_growth_%"
    ]
]

growth.to_csv(
    OUTPUT / "growth_metrics.csv",
    index=False
)

print("="*60)
print("Growth Metrics Generated Successfully")
print("="*60)
print("Rows:", len(growth))