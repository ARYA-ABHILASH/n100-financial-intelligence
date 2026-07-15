import pandas as pd
from pathlib import Path

DATA = Path("output/rankings")
OUTPUT = Path("output/screener")

OUTPUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA / "company_rankings.csv")

# -----------------------------
# Quality Growth Screener
# -----------------------------
quality_growth = df[
    (df["health_score"] >= 70) &
    (df["roe_calculated"] >= 15) &
    (df["roce_calculated"] >= 15)
]

quality_growth.to_csv(
    OUTPUT / "quality_growth.csv",
    index=False
)

# -----------------------------
# Debt-Free Screener
# -----------------------------
debt_free = df[
    df["debt_equity"] <= 0.5
]

debt_free.to_csv(
    OUTPUT / "debt_free.csv",
    index=False
)

# -----------------------------
# High Growth Screener
# -----------------------------
high_growth = df[
    df["sales_growth_%"] >= 15
]

high_growth.to_csv(
    OUTPUT / "high_growth.csv",
    index=False
)

print("=" * 60)
print("Investment Screeners Generated")
print("=" * 60)
print("Quality Growth :", len(quality_growth))
print("Debt Free      :", len(debt_free))
print("High Growth    :", len(high_growth))