import streamlit as st
import pandas as pd

def show():

    st.title("📈 Revenue Trend Analysis")

    df = pd.read_csv(
        "output/trends/revenue_trends.csv"
    )

    company = st.selectbox(
        "Select Company",
        sorted(df["company_id"].unique())
    )

    filtered = df[
        df["company_id"] == company
    ]

    col1, col2 = st.columns(2)

    latest = filtered.iloc[-1]

    col1.metric(
        "Latest Revenue",
        latest["sales"]
    )

    if pd.notna(latest["sales_growth_%"]):
        col2.metric(
            "Growth %",
            round(latest["sales_growth_%"], 2)
        )
    else:
        col2.metric(
            "Growth %",
            "N/A"
        )

    st.markdown("---")

    st.line_chart(
        filtered.set_index("year")["sales"]
    )

    st.markdown("---")

    st.dataframe(
        filtered,
        use_container_width=True
    )

    st.download_button(
        "📥 Download Revenue Trend",
        filtered.to_csv(index=False),
        file_name=f"{company}_revenue.csv",
        mime="text/csv"
    )