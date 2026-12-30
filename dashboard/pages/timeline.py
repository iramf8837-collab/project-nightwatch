"""Incident Timeline page"""
import streamlit as st
import pandas as pd
from data_loader import load_all_events


def render():
    st.title("Incident Timeline")
    st.caption("Chronological investigation timeline")

    events = load_all_events()
    if not events:
        st.warning("No events loaded.")
        return

    df = pd.DataFrame(events)

    # Ensure timestamp is clean string
    df["timestamp"] = df["timestamp"].astype(str).str.replace("\ufeff", "", regex=False)

    # Filter by category
    categories = df["type"].unique().tolist()
    selected = st.multiselect(
        "Filter by category",
        categories,
        default=categories,
    )

    filtered = df[df["type"].isin(selected)]

    # Sort by timestamp
    filtered = filtered.sort_values("timestamp")

    st.markdown(f"**{len(filtered)} events**")

    # Display timeline
    for _, row in filtered.iterrows():
        sev = row.get("severity", "INFO")
        st.markdown(
            f"""
            <div class="event-row sev-{sev}">
                <b>{row['timestamp']}</b> — <b>{sev}</b> — {row['source']}<br>
                <span style="color:#ccd6e0;">{row['message']}</span><br>
                <span style="color:#8899aa; font-size:0.8rem;">{row['detail']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )