import pandas as pd
from pathlib import Path

DATA = Path("data/processed")
OUTPUT = Path("output/ratios")
OUTPUT.mkdir(parents=True, exist_ok=True)

pl = pd.read_csv(DATA / "profitandloss.csv")
bs = pd.read_csv(DATA / "balancesheet.csv")
cf = pd.read_csv(DATA / "cashflow.csv")

# Merge datasets
df = pl.merge(
    bs,
    on=["company_id", "year"],
    how="inner"
)

df = df.merge(
    cf,
    on=["company_id", "year"],
    how="inner"
)

# -------------------------
# Financial Ratios
# -------------------------

# ROE
df["roe_calculated"] = (
    df["net_profit"] /
    (df["equity_capital"] + df["reserves"])
) * 100

# ROCE
capital_employed = df["total_assets"] - df["other_liabilities"]

df["roce_calculated"] = (
    df["operating_profit"] /
    capital_employed
) * 100

# Debt Equity
df["debt_equity"] = (
    df["borrowings"] /
    (df["equity_capital"] + df["reserves"])
)

# Net Profit Margin
df["net_profit_margin"] = (
    df["net_profit"] /
    df["sales"]
) * 100

# Operating Margin
df["operating_margin"] = (
    df["operating_profit"] /
    df["sales"]
) * 100

# Interest Coverage
df["interest_coverage"] = (
    df["profit_before_tax"] /
    df["interest"]
)

# Free Cash Flow
df["free_cash_flow"] = (
    df["operating_activity"] +
    df["investing_activity"]
)

# Export
df.to_csv(
    OUTPUT / "financial_ratios_engine.csv",
    index=False
)

print("Financial Ratio Engine Completed Successfully")
print("Rows:", len(df))
print("Saved:", OUTPUT / "financial_ratios_engine.csv")