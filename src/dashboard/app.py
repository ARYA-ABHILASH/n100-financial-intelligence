import streamlit as st
import pandas as pd

import company
import screener
import sector
import analytics

st.set_page_config(
    page_title="N100 Financial Intelligence Platform",
    page_icon="📈",
    layout="wide"
)

st.sidebar.title("📈 N100 Financial Intelligence")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🏢 Company Analysis",
        "💹 Investment Screeners",
        "🏭 Sector Analysis",
        "📊 Analytics"
    ]
)

# ==========================
# HOME PAGE
# ==========================
if page == "🏠 Home":

    companies = pd.read_csv("data/processed/companies.csv")
    rankings = pd.read_csv("output/rankings/company_rankings.csv")

    st.title("📈 N100 Financial Intelligence Platform")

    st.markdown(
        """
        ### Financial Analytics Dashboard

        Analyze companies using financial ratios, rankings,
        investment screeners and trend analytics.
        """
    )

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Companies",
        len(companies)
    )

    col2.metric(
        "Ranked Companies",
        len(rankings)
    )

    col3.metric(
        "Highest Health Score",
        round(rankings["health_score"].max(),2)
    )

    col4.metric(
        "Average Health Score",
        round(rankings["health_score"].mean(),2)
    )

    st.markdown("---")

    st.subheader("🏆 Top 10 Ranked Companies")

    top10 = rankings.sort_values(
        "health_score",
        ascending=False
    ).head(10)

    st.dataframe(
        top10,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Project Modules")

    st.success("✔ Company Analysis")

    st.success("✔ Financial Rankings")

    st.success("✔ Investment Screeners")

    st.success("✔ Sector Comparison")

    st.success("✔ Revenue Trend Analysis")

    st.success("✔ Cash Flow Trend Analysis")

# ==========================
# COMPANY PAGE
# ==========================

elif page == "🏢 Company Analysis":
    company.show()

# ==========================
# SCREENER
# ==========================

elif page == "💹 Investment Screeners":
    screener.show()

# ==========================
# SECTOR
# ==========================

elif page == "🏭 Sector Analysis":
    sector.show()

# ==========================
# ANALYTICS
# ==========================

elif page == "📊 Analytics":
    analytics.show()