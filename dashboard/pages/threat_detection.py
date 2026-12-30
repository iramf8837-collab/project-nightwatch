"""Threat Detection page"""
import streamlit as st
from detection import run_detections


def render():
    st.title("Threat Detection")
    st.caption("Detection rules applied to loaded evidence")

    detections = run_detections()
    if not detections:
        st.info("No detections triggered.")
        return

    for i, d in enumerate(detections):
        with st.expander(f"{d['severity']} — {d['name']}"):
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"**Detection:** {d['name']}")
                st.markdown(f"**Severity:** {d['severity']}")
                st.markdown(f"**Timestamp:** {d['timestamp']}")
                st.markdown(f"**Host:** {d['host']}")
            with c2:
                st.markdown(f"**Destination:** {d['destination']}")
                st.markdown(f"**Reason:** {d['reason']}")
                st.markdown(f"**Evidence:** {d['evidence']}")
                st.markdown(f"**Action:** {d['action']}")

            # Status tracking in session state
            key = f"status_{i}"
            if key not in st.session_state:
                st.session_state[key] = "New"

            new_status = st.radio(
                "Alert status",
                ["New", "Under Investigation", "Resolved", "False Positive"],
                index=["New", "Under Investigation", "Resolved", "False Positive"].index(st.session_state[key]),
                key=f"radio_{i}",
            )
            if new_status != st.session_state[key]:
                st.session_state[key] = new_status