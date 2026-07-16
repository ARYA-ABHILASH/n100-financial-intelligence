import streamlit as st
import pandas as pd

def show():

    st.title("🏢 Company Analysis")

    companies = pd.read_csv("data/processed/companies.csv")

    rankings = pd.read_csv(
        "output/rankings/company_rankings.csv"
    )

    company = st.selectbox(
        "Select Company",
        sorted(companies["company_name"])
    )

    info = companies[
        companies["company_name"] == company
    ]

    st.markdown("---")

    st.subheader("Company Information")

    st.dataframe(
        info,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Ranking")

    rank = rankings[
        rankings["company_id"] ==
        info.iloc[0]["id"]
    ]

    if len(rank) > 0:

        col1, col2 = st.columns(2)

        col1.metric(
            "Health Score",
            round(rank.iloc[0]["health_score"],2)
        )

        col2.metric(
            "Rating",
            rank.iloc[0]["rating"]
        )

        st.dataframe(
            rank,
            use_container_width=True
        )

    else:
        st.warning("Ranking not available for this company.")