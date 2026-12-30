"""Indicators of Compromise page"""
import streamlit as st
import pandas as pd
from data_loader import load_iocs


def render():
    st.title("Indicators of Compromise")
    st.caption("Extracted IOCs from investigation")

    iocs = load_iocs()
    if not iocs:
        st.warning("No IOCs loaded. Check results/ioc-report-a.csv and ioc-report-b.csv.")
        return

    df = pd.DataFrame(iocs)

    # Search
    search = st.text_input("🔍 Search IOC", placeholder="IP, base64, user...")
    if search:
        q = search.lower()
        df = df[
            df["indicator"].astype(str).str.lower().str.contains(q, na=False)
            | df["context"].astype(str).str.lower().str.contains(q, na=False)
        ]

    st.download_button(
        "📥 Export IOCs (CSV)",
        data=df.to_csv(index=False),
        file_name="nightwatch-iocs.csv",
        mime="text/csv",
    )

    st.markdown(f"**{len(df)} IOCs**")
    st.dataframe(df, use_container_width=True)