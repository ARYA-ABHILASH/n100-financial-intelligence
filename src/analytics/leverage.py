import pandas as pd

# ---------------------------------------------------
# Financial Risk Grade
# ---------------------------------------------------

def grade(score):

    if score >= 90:
        return "A+"

    elif score >= 75:
        return "A"

    elif score >= 60:
        return "B"

    elif score >= 40:
        return "C"

    return "D"


# ---------------------------------------------------
# Main Function
# ---------------------------------------------------

def run(df):

    df = df.copy()

    # ---------------------------------------------
    # Debt Free
    # ---------------------------------------------

    df["debt_free"] = df["borrowings"] == 0

    # ---------------------------------------------
    # High Leverage
    # ---------------------------------------------

    df["high_leverage"] = (
        df["debt_equity"] > 2
    )

    # ---------------------------------------------
    # Interest Warning
    # ---------------------------------------------

    df["interest_warning"] = (
        df["interest_coverage"] < 1.5
    )

    # ---------------------------------------------
    # Net Debt
    # ---------------------------------------------

    df["net_debt"] = (
        df["borrowings"]
        - df["investments"]
    )

    # ---------------------------------------------
    # Asset Turnover
    # ---------------------------------------------

    df["asset_turnover"] = (
        df["sales"]
        / df["total_assets"]
    )

    # ---------------------------------------------
    # Financial Risk Score
    # ---------------------------------------------

    scores = []

    for _, row in df.iterrows():

        score = 100

        # Debt

        if row["debt_equity"] > 5:
            score -= 40

        elif row["debt_equity"] > 2:
            score -= 25

        elif row["debt_equity"] > 1:
            score -= 10

        # Interest

        if pd.notna(row["interest_coverage"]):

            if row["interest_coverage"] < 1:
                score -= 35

            elif row["interest_coverage"] < 2:
                score -= 20

            elif row["interest_coverage"] < 5:
                score -= 10

        # Asset Turnover

        if row["asset_turnover"] < 0.5:
            score -= 20

        elif row["asset_turnover"] < 1:
            score -= 10

        scores.append(max(score, 0))

    df["financial_risk_score"] = scores

    df["risk_grade"] = (
        df["financial_risk_score"]
        .apply(grade)
    )

    return df