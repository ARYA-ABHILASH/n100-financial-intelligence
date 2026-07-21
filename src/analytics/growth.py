import numpy as np
import pandas as pd


# -------------------------------------------------------
# CAGR FUNCTION
# -------------------------------------------------------

def calculate_cagr(start, end, years):

    if pd.isna(start) or pd.isna(end):
        return None, "MISSING"

    if years <= 0:
        return None, "INVALID"

    if start == 0:
        return None, "ZERO_BASE"

    if start > 0 and end > 0:

        value = ((end / start) ** (1 / years) - 1) * 100

        return round(value, 2), "OK"

    if start > 0 and end < 0:
        return None, "DECLINE_TO_LOSS"

    if start < 0 and end > 0:
        return None, "TURNAROUND"

    if start < 0 and end < 0:
        return None, "BOTH_NEGATIVE"

    return None, "UNKNOWN"


# -------------------------------------------------------
# GROWTH ENGINE
# -------------------------------------------------------

def run(df):

    df = df.copy()

    df = df.sort_values(
        ["company_id", "year"]
    )

    revenue_cagr = []
    revenue_flag = []

    pat_cagr = []
    pat_flag = []

    eps_cagr = []
    eps_flag = []

    for company in df.company_id.unique():

        temp = df[df.company_id == company].copy()

        temp = temp.sort_values("year")

        sales = temp.sales.tolist()

        profits = temp.net_profit.tolist()

        eps = temp.eps.tolist()

        rc = [None] * len(temp)
        rf = ["INSUFFICIENT"] * len(temp)

        pc = [None] * len(temp)
        pf = ["INSUFFICIENT"] * len(temp)

        ec = [None] * len(temp)
        ef = ["INSUFFICIENT"] * len(temp)

        for i in range(5, len(temp)):

            rc[i], rf[i] = calculate_cagr(
                sales[i - 5],
                sales[i],
                5
            )

            pc[i], pf[i] = calculate_cagr(
                profits[i - 5],
                profits[i],
                5
            )

            ec[i], ef[i] = calculate_cagr(
                eps[i - 5],
                eps[i],
                5
            )

        revenue_cagr.extend(rc)
        revenue_flag.extend(rf)

        pat_cagr.extend(pc)
        pat_flag.extend(pf)

        eps_cagr.extend(ec)
        eps_flag.extend(ef)

    df["revenue_cagr_5yr"] = revenue_cagr
    df["revenue_cagr_flag"] = revenue_flag

    df["pat_cagr_5yr"] = pat_cagr
    df["pat_cagr_flag"] = pat_flag

    df["eps_cagr_5yr"] = eps_cagr
    df["eps_cagr_flag"] = eps_flag

    # Growth Score

    score = []

    for _, row in df.iterrows():

        s = 0

        if pd.notna(row["revenue_cagr_5yr"]):
            s += min(row["revenue_cagr_5yr"], 30)

        if pd.notna(row["pat_cagr_5yr"]):
            s += min(row["pat_cagr_5yr"], 35)

        if pd.notna(row["eps_cagr_5yr"]):
            s += min(row["eps_cagr_5yr"], 35)

        score.append(max(0, round(s)))

    df["growth_score"] = score

    grade = []

    for s in score:

        if s >= 90:
            grade.append("A+")

        elif s >= 75:
            grade.append("A")

        elif s >= 60:
            grade.append("B")

        elif s >= 40:
            grade.append("C")

        else:
            grade.append("D")

    df["growth_grade"] = grade

    return df