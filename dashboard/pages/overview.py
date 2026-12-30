"""Overview page"""
import streamlit as st
import pandas as pd
from data_loader import load_report_data
from detection import run_detections


def render():
    st.title("Overview")
    st.caption("Real-time security monitoring summary")

    data = load_report_data()
    events = data["events"]

    # ==================== METRICS ====================
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1:
        st.metric("Total Events", data["total_events"])
    with c2:
        st.metric("Critical Alerts", data["critical"])
    with c3:
        st.metric("Warnings", data["warnings"])
    with c4:
        st.metric("Info Events", data["info"])
    with c5:
        st.metric("Active Investigations", "2")
    with c6:
        last = events[-1]["timestamp"] if events else "—"
        last = str(last).replace("\ufeff", "")
        st.metric("Last Event", last)

    st.markdown("---")

    # ==================== SEVERITY DISTRIBUTION ====================
    st.markdown('<div class="section-title">Severity Distribution</div>', unsafe_allow_html=True)
    if events:
        try:
            df = pd.DataFrame(events)
            sev_counts = df["severity"].value_counts()
            st.bar_chart(sev_counts)
            st.caption("Events grouped by severity")
        except Exception as e:
            st.warning(f"Chart error: {e}")
    else:
        st.info("No events loaded.")

    st.markdown("---")

    # ==================== RECENT EVENTS ====================
    st.markdown('<div class="section-title">Recent Security Events</div>', unsafe_allow_html=True)
    if events:
        try:
            df = pd.DataFrame(events[-15:])
            df["timestamp"] = df["timestamp"].astype(str).str.replace("\ufeff", "", regex=False)
            display_df = df[["timestamp", "severity", "source", "message"]]
            st.dataframe(display_df, use_container_width=True)
        except Exception as e:
            st.warning(f"Table error: {e}")
    else:
        st.info("No events loaded.")

    st.markdown("---")

    # ==================== DETECTIONS ====================
    st.markdown('<div class="section-title">Detection Summary</div>', unsafe_allow_html=True)
    try:
        detections = run_detections()
        if detections:
            for d in detections[:5]:
                sev = d.get("severity", "INFO")
                st.markdown(
                    f"""
                    <div class="event-row sev-{sev}">
                        <b>{sev}</b> — {d.get('name', 'Detection')}<br>
                        <span style="color:#8899aa;">{d.get('reason', '')}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("No detections triggered.")
    except Exception as e:
        st.warning(f"Detection error: {e}")