import streamlit as st
import pandas as pd

def show():

    st.title("💹 Investment Screeners")

    option = st.selectbox(
        "Select Screener",
        [
            "Quality Growth",
            "High Growth"
        ]
    )

    if option == "Quality Growth":

        df = pd.read_csv(
            "output/screener/quality_growth.csv"
        )

    else:

        df = pd.read_csv(
            "output/screener/high_growth.csv"
        )

    col1, col2 = st.columns(2)

    col1.metric(
        "Companies Found",
        len(df)
    )

    if len(df) > 0:

        col2.metric(
            "Highest Health Score",
            round(df["health_score"].max(),2)
        )

    st.dataframe(
        df,
        use_container_width=True
    )

    st.download_button(
        "📥 Download CSV",
        df.to_csv(index=False),
        file_name=f"{option.lower().replace(' ','_')}.csv",
        mime="text/csv"
    )