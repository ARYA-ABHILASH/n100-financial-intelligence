import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from streamlit_option_menu import option_menu

# -------------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------------

st.set_page_config(
    page_title="N100 Financial Intelligence Platform",
    page_icon="📈",
    layout="wide"
)

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

DATA = Path("output/analytics/financial_analytics.csv")

if not DATA.exists():
    st.error("financial_analytics.csv not found.")
    st.stop()

df = pd.read_csv(DATA)

latest = (
    df.sort_values("investment_score", ascending=False)
      .drop_duplicates("company_id")
)
# Safe helper function
def get_col(column, default=0):
    if column in latest.columns:
        return latest[column]
    return pd.Series([default] * len(latest))
# -------------------------------------------------------
# CSS
# -------------------------------------------------------

st.markdown("""
<style>

.main{
    background:#0E1117;
}

.block-container{
    padding-top:1rem;
}

div[data-testid="metric-container"]{
    background:#1c1f26;
    border-radius:12px;
    padding:15px;
    border:1px solid #30363d;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# TITLE
# -------------------------------------------------------

st.title("📈 N100 Financial Intelligence Platform")

# -------------------------------------------------------
# MENU
# -------------------------------------------------------

selected = option_menu(
    menu_title=None,
    options=[
        "Dashboard",
        "Companies",
        "Sector",
        "Screener",
        "Analytics"
    ],
    icons=[
        "house",
        "building",
        "diagram-3",
        "search",
        "graph-up"
    ],
    orientation="horizontal"
)

# =======================================================
# DASHBOARD
# =======================================================
if selected == "Dashboard":

    st.header("📊 Market Overview")

    total = latest["company_id"].nunique()

    recommendation = get_col("recommendation", "")

    strong_buy = (recommendation == "⭐⭐ Strong Buy").sum()
    buy = (recommendation == "⭐ Buy").sum()
    hold = (recommendation == "Hold").sum()
    avoid = (recommendation == "Avoid").sum()

    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("🏢 Companies", total)
    c2.metric("🟢 Strong Buy", strong_buy)
    c3.metric("🔵 Buy", buy)
    c4.metric("🟡 Hold", hold)
    c5.metric("🔴 Avoid", avoid)

    st.divider()

    left, right = st.columns([2, 1])

    with left:

        st.subheader("🏆 Top Investment Opportunities")

        top10 = latest.head(10)

        fig = px.bar(
            top10,
            x="company_id",
            y="investment_score",
            color="recommendation",
            text="investment_score",
            template="plotly_dark"
        )

        fig.update_layout(height=500)

        st.plotly_chart(fig, use_container_width=True)

    with right:

        st.subheader("Recommendation Distribution")

        pie = px.pie(
            latest,
            names="recommendation",
            hole=0.6,
            template="plotly_dark"
        )

        pie.update_traces(textposition="inside")

        st.plotly_chart(pie, use_container_width=True)

    st.divider()

    columns = [
        "company_id",
        "investment_score",
        "recommendation"
    ]

    for c in [
        "financial_risk_score",
        "growth_score",
        "cashflow_score"
    ]:
        if c in latest.columns:
            columns.append(c)

    st.dataframe(
        top10[columns],
        use_container_width=True,
        hide_index=True
    )
# =======================================================
# COMPANY PAGE
# =======================================================
elif selected == "Companies":

    st.header("🏢 Company Analysis")

    company = st.selectbox(
        "Select Company",
        sorted(latest.company_id.unique())
    )

    data = latest[latest.company_id == company]

    row = data.iloc[0]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Investment Score",
        row.get("investment_score", "-")
    )

    c2.metric(
        "Recommendation",
        row.get("recommendation", "-")
    )

    c3.metric(
        "Risk Score",
        row.get("financial_risk_score", "-")
    )

    st.divider()

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )
# =======================================================
# SECTOR PAGE
# =======================================================

elif selected=="Sector":

    st.header("🏭 Sector Analysis")

    st.info("Sector dashboard coming next.")

# =======================================================
# SCREENER
# =======================================================
elif selected == "Screener":

    st.header("🔎 Investment Screener")

    minimum = st.slider(
        "Minimum Investment Score",
        0,
        100,
        70
    )

    recommendation = st.selectbox(
        "Recommendation",
        [
            "All",
            "⭐⭐ Strong Buy",
            "⭐ Buy",
            "Hold",
            "Avoid"
        ]
    )

    filtered = latest[
        latest["investment_score"] >= minimum
    ]

    if recommendation != "All":
        filtered = filtered[
            filtered["recommendation"] == recommendation
        ]

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )
# =======================================================
# ANALYTICS
# =======================================================
elif selected == "Analytics":

    st.header("📊 Financial Analytics")

    st.subheader("Summary")

    st.write(latest.describe(include="all"))

    st.divider()

    st.dataframe(
        latest,
        use_container_width=True,
        hide_index=True
    )