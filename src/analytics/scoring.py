import pandas as pd


def recommendation(score):

    if score >= 85:
        return "⭐⭐ Strong Buy"
    elif score >= 70:
        return "⭐ Buy"
    elif score >= 50:
        return "Hold"
    else:
        return "Avoid"


def grade(score):

    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "D"


def run(df):

    df = df.copy()

    required = [
        "profitability_score",
        "growth_score",
        "cashflow_score",
        "financial_risk_score",
    ]

    for col in required:

        if col not in df.columns:
            df[col] = 0

    df["investment_score"] = (
        df["profitability_score"] * 0.35
        + df["growth_score"] * 0.25
        + df["cashflow_score"] * 0.20
        + df["financial_risk_score"] * 0.20
    )

    df["investment_score"] = (
        df["investment_score"]
        .round()
        .clip(0, 100)
        .astype(int)
    )

    df["recommendation"] = df["investment_score"].apply(recommendation)

    # NEW COLUMN
    df["overall_grade"] = df["investment_score"].apply(grade)

    return df