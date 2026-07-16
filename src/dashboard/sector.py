import streamlit as st
import pandas as pd

def show():

    st.title("🏭 Sector Analysis")

    df = pd.read_csv(
        "output/sector/peer_comparison.csv"
    )

    sectors = sorted(
        df["broad_sector"].dropna().unique()
    )

    sector = st.selectbox(
        "Select Sector",
        sectors
    )

    filtered = df[
        df["broad_sector"] == sector
    ].sort_values(
        "health_score",
        ascending=False
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Companies",
        len(filtered)
    )

    col2.metric(
        "Average Health Score",
        round(filtered["health_score"].mean(), 2)
    )

    st.markdown("---")

    st.subheader(f"Top Companies in {sector}")

    st.dataframe(
        filtered,
        use_container_width=True
    )

    st.download_button(
        "📥 Download Sector Data",
        filtered.to_csv(index=False),
        file_name=f"{sector}_companies.csv",
        mime="text/csv"
    )