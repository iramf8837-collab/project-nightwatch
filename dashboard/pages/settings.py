"""Settings page"""
import streamlit as st
from config import DEFAULT_REFRESH_MS


def render():
    st.title("Settings")
    st.caption("Dashboard configuration")

    st.subheader("Refresh Settings")
    refresh = st.number_input("Auto-refresh interval (ms)", min_value=1000, max_value=10000, value=DEFAULT_REFRESH_MS, step=500)
    st.caption(f"Current: {refresh}ms ({refresh/1000:.1f}s)")

    st.subheader("Data Sources")
    st.markdown("- `results/` — CSV analysis outputs")
    st.markdown("- `evidence/` — Raw evidence files")
    st.markdown("- `live-alerts.log` — Live alert log")

    st.subheader("About")
    st.markdown("**PROJECT NIGHTWATCH**")
    st.markdown("Mini Security Operations Centre (SOC) dashboard")
    st.markdown("Meezan Logistics (Pvt) Ltd | 2026-11-15")