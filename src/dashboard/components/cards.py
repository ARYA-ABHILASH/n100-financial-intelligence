import streamlit as st

def metric_card(title, value, color="#00C853"):

    st.markdown(
        f"""
        <div style="
            background:#1b1f27;
            border-radius:16px;
            padding:18px;
            border-left:6px solid {color};
            box-shadow:0 4px 15px rgba(0,0,0,0.35);
            text-align:center;
            height:110px;
        ">
            <div style="
                color:#AAB7C4;
                font-size:16px;
                font-weight:600;
            ">
                {title}
            </div>

            <div style="
                color:white;
                font-size:34px;
                font-weight:700;
                margin-top:10px;
            ">
                {value}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )