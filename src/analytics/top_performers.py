import pandas as pd
import numpy as np


def recommendation(score):

    if score >= 85:
        return "⭐⭐ Strong Buy"

    elif score >= 70:
        return "⭐ Buy"

    elif score >= 50:
        return "Hold"

    return "Avoid"


def run(df):

    df = df.copy()

    # -----------------------------
    # Ensure required columns exist
    # -----------------------------

    required = [
        "profitability_score",
        "growth_score",
        "cashflow_score",
        "financial_risk_score"
    ]

    for col in required:

        if col not in df.columns:

            df[col] = 0

    # -----------------------------
    # Composite Investment Score
    # -----------------------------

    df["investment_score"] = (

        df["profitability_score"] * 0.35 +

        df["growth_score"] * 0.25 +

        df["cashflow_score"] * 0.20 +

        df["financial_risk_score"] * 0.20

    ).round(0)

    df["investment_score"] = (
        df["investment_score"]
        .clip(0, 100)
        .astype(int)
    )

    # -----------------------------
    # Recommendation
    # -----------------------------

    df["recommendation"] = (
        df["investment_score"]
        .apply(recommendation)
    )

    # -----------------------------
    # Overall Grade
    # -----------------------------

    grades = []

    for score in df["investment_score"]:

        if score >= 90:
            grades.append("A+")

        elif score >= 80:
            grades.append("A")

        elif score >= 70:
            grades.append("B")

        elif score >= 60:
            grades.append("C")

        else:
            grades.append("D")

    df["overall_grade"] = grades

    return df