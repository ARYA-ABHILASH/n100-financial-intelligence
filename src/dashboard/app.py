import streamlit as st
import pandas as pd
from pathlib import Path

# ----------------------------------------
# Page Configuration
# ----------------------------------------
st.set_page_config(
    page_title="N100 Financial Intelligence",
    page_icon="📈",
    layout="wide"
)

st.title("📈 N100 Financial Intelligence Platform")
st.markdown("---")

# ----------------------------------------
# Load Data
# ----------------------------------------
DATA = Path("output/ratios")

try:
    df = pd.read_csv(DATA / "final_kpi_table.csv")
    df = df.drop_duplicates(subset=["company_id", "year"])
except:
    st.error("Cannot find final_kpi_table.csv")
    st.stop()

# ----------------------------------------
# KPI Cards
# ----------------------------------------
companies = df["company_id"].nunique()
records = len(df)
avg_health = round(df["health_score"].mean(), 2)
avg_roe = round(df["roe_calculated"].mean(), 2)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Companies", companies)
c2.metric("Financial Records", records)
c3.metric("Average Health Score", avg_health)
c4.metric("Average ROE", f"{avg_roe}%")

st.markdown("---")

# ----------------------------------------
# Company Selector
# ----------------------------------------
company = st.selectbox(
    "Select Company",
    sorted(df["company_id"].unique())
)

company_df = df[df["company_id"] == company].sort_values("year")

st.subheader(f"{company} Financial Performance")

st.dataframe(
    company_df[
        [
            "year",
            "sales",
            "net_profit",
            "roe_calculated",
            "roce_calculated",
            "health_score",
        ]
    ]
)

st.line_chart(
    company_df.set_index("year")["sales"]
)

st.line_chart(
    company_df.set_index("year")["health_score"]
)