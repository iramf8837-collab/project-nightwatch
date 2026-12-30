"""Network Activity page"""
import streamlit as st
import pandas as pd
from data_loader import load_all_events


def render():
    st.title("Network Activity")
    st.caption("Network connections extracted from evidence")

    events = load_all_events()
    if not events:
        st.warning("No events loaded.")
        return

    # Extract network-related events
    net_events = [e for e in events if e.get("type") in ("BEACON", "BACKUP", "LIVE")]

    if not net_events:
        st.info("No network events available.")
        return

    df = pd.DataFrame(net_events)

    # Summary
    c1, c2, c3 = st.columns(3)
    with c1:
        st.metric("Total Network Events", len(df))
    with c2:
        st.metric("Unique Sources", df["source"].nunique())
    with c3:
        st.metric("Event Types", df["type"].nunique())

    st.markdown("---")
    st.subheader("Network Events Table")

    display_df = df[["timestamp", "type", "source", "message", "detail"]].copy()
    display_df["timestamp"] = display_df["timestamp"].astype(str).str.replace("\ufeff", "", regex=False)
    st.dataframe(display_df, use_container_width=True)