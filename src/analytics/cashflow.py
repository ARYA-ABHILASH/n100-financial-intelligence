import numpy as np
import pandas as pd


def classify_pattern(cfo, cfi, cff):

    s1 = "+" if cfo >= 0 else "-"
    s2 = "+" if cfi >= 0 else "-"
    s3 = "+" if cff >= 0 else "-"

    pattern = f"({s1},{s2},{s3})"

    mapping = {
        "(+,-,-)": "Reinvestor",
        "(+,+,-)": "Liquidating Assets",
        "(-,+,+)": "Distress Signal",
        "(-,-,+)": "Growth Funded by Debt",
        "(+,+,+)": "Cash Accumulator",
        "(-,-,-)": "Pre-Revenue",
        "(+,-,+)": "Mixed",
        "(-,+,-)": "Weak Cash Generation"
    }

    return mapping.get(pattern, "Unknown")


def run(df):

    df = df.copy()

    # --------------------------------------------------
    # Free Cash Flow
    # --------------------------------------------------

    df["free_cash_flow"] = (
        df["operating_activity"] +
        df["investing_activity"]
    )

    # --------------------------------------------------
    # CFO Quality
    # --------------------------------------------------

    df["cfo_pat_ratio"] = np.where(
        df["net_profit"] == 0,
        np.nan,
        df["operating_activity"] / df["net_profit"]
    )

    quality = []

    for value in df["cfo_pat_ratio"]:

        if pd.isna(value):
            quality.append("Unknown")

        elif value > 1:
            quality.append("High Quality")

        elif value >= 0.5:
            quality.append("Moderate")

        else:
            quality.append("Accrual Risk")

    df["cfo_quality"] = quality

    # --------------------------------------------------
    # CapEx Intensity
    # --------------------------------------------------

    df["capex_intensity"] = np.where(
        df["sales"] == 0,
        np.nan,
        abs(df["investing_activity"]) /
        df["sales"] * 100
    )

    capex_grade = []

    for value in df["capex_intensity"]:

        if pd.isna(value):
            capex_grade.append("Unknown")

        elif value < 3:
            capex_grade.append("Asset Light")

        elif value < 8:
            capex_grade.append("Moderate")

        else:
            capex_grade.append("Capital Intensive")

    df["capex_type"] = capex_grade

    # --------------------------------------------------
    # FCF Conversion
    # --------------------------------------------------

    df["fcf_conversion"] = np.where(
        df["operating_profit"] == 0,
        np.nan,
        df["free_cash_flow"] /
        df["operating_profit"] * 100
    )

    # --------------------------------------------------
    # Capital Allocation Pattern
    # --------------------------------------------------

    patterns = []

    for _, row in df.iterrows():

        patterns.append(

            classify_pattern(

                row["operating_activity"],

                row["investing_activity"],

                row["financing_activity"]

            )

        )

    df["capital_pattern"] = patterns

    # --------------------------------------------------
    # Cashflow Score
    # --------------------------------------------------

    score = []

    for _, row in df.iterrows():

        s = 0

        if row["operating_activity"] > 0:
            s += 30

        if row["free_cash_flow"] > 0:
            s += 30

        if row["cfo_quality"] == "High Quality":
            s += 20

        if row["capex_type"] == "Asset Light":
            s += 20

        score.append(s)

    df["cashflow_score"] = score

    return df