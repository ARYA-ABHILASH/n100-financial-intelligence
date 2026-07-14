import pandas as pd
from pathlib import Path

OUTPUT = Path("output/ratios")

ratios = pd.read_csv(OUTPUT / "financial_ratios_engine.csv")

# Score starts at 0
ratios["health_score"] = 0

# ROE
ratios.loc[ratios["roe_calculated"] >= 20, "health_score"] += 20
ratios.loc[
    (ratios["roe_calculated"] >= 10) &
    (ratios["roe_calculated"] < 20),
    "health_score"
] += 10

# ROCE
ratios.loc[ratios["roce_calculated"] >= 20, "health_score"] += 20
ratios.loc[
    (ratios["roce_calculated"] >= 10) &
    (ratios["roce_calculated"] < 20),
    "health_score"
] += 10

# Net Profit Margin
ratios.loc[ratios["net_profit_margin"] >= 15, "health_score"] += 20
ratios.loc[
    (ratios["net_profit_margin"] >= 8) &
    (ratios["net_profit_margin"] < 15),
    "health_score"
] += 10

# Debt Equity
ratios.loc[ratios["debt_equity"] <= 0.5, "health_score"] += 20
ratios.loc[
    (ratios["debt_equity"] > 0.5) &
    (ratios["debt_equity"] <= 1),
    "health_score"
] += 10

# Interest Coverage
ratios.loc[ratios["interest_coverage"] >= 5, "health_score"] += 20
ratios.loc[
    (ratios["interest_coverage"] >= 2) &
    (ratios["interest_coverage"] < 5),
    "health_score"
] += 10

# Rating
def rating(score):
    if score >= 80:
        return "Excellent"
    elif score >= 65:
        return "Good"
    elif score >= 50:
        return "Average"
    elif score >= 35:
        return "Weak"
    else:
        return "Poor"

ratios["rating"] = ratios["health_score"].apply(rating)

ratios[
    [
        "company_id",
        "year",
        "health_score",
        "rating"
    ]
].to_csv(
    OUTPUT / "health_score.csv",
    index=False
)

print("=" * 60)
print("Health Score Generated Successfully")
print("=" * 60)