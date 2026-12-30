"""Security Events page"""
import streamlit as st
import pandas as pd
from data_loader import load_all_events


def render():
    st.title("Security Events")
    st.caption("Full event investigation table")

    events = load_all_events()
    if not events:
        st.warning("No events loaded.")
        return

    df = pd.DataFrame(events)

    # ==================== FILTERS ====================
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        search = st.text_input("🔍 Search", placeholder="message, source, detail")
    with c2:
        sev_filter = st.multiselect("Severity", df["severity"].unique().tolist(), default=df["severity"].unique().tolist())
    with c3:
        type_filter = st.multiselect("Type", df["type"].unique().tolist(), default=df["type"].unique().tolist())
    with c4:
        if st.button("Clear Filters"):
            st.rerun()

    # ==================== APPLY FILTERS ====================
    filtered = df[df["severity"].isin(sev_filter) & df["type"].isin(type_filter)]
    if search:
        q = search.lower()
        filtered = filtered[
            filtered["message"].str.lower().str.contains(q, na=False)
            | filtered["source"].str.lower().str.contains(q, na=False)
            | filtered["detail"].str.lower().str.contains(q, na=False)
        ]

    # ==================== EXPORT ====================
    st.download_button(
        "📥 Export filtered events (CSV)",
        data=filtered.to_csv(index=False),
        file_name="nightwatch-events.csv",
        mime="text/csv",
    )

    st.markdown(f"**{len(filtered)} of {len(df)} events**")
    st.dataframe(filtered, use_container_width=True)

    # ==================== EVENT DETAIL ====================
    if not filtered.empty:
        st.markdown("---")
        st.subheader("Event Detail")
        idx = st.number_input("Select event row", min_value=0, max_value=len(filtered) - 1, value=0)
        row = filtered.iloc[idx]
        st.json(row.to_dict())