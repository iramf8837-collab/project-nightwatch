"""Investigation page"""
import streamlit as st
from data_loader import load_evidence_file, load_all_events


def render():
    st.title("Investigation")
    st.caption("IR-2026-0147 — C2 Beaconing Investigation")

    # Incident info
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Incident ID:** IR-2026-0147")
        st.markdown("**Title:** C2 Beaconing")
        st.markdown("**Severity:** CRITICAL")
        st.markdown("**Status:** Under Investigation")
    with c2:
        st.markdown("**Affected Host:** FIN-WS-047 (10.10.4.47)")
        st.markdown("**Destination:** 203.0.113.88")
        st.markdown("**First Observed:** 2026-11-15 03:47:14")
        st.markdown("**Last Observed:** 2026-11-15 03:52:32")

    st.markdown("---")

    # Summary
    st.subheader("Incident Summary")
    st.write(
        "A Finance workstation (FIN-WS-047) has been observed making periodic HTTP "
        "requests to an unknown external IP (203.0.113.88) with base64-encoded payloads. "
        "The interval (~62 seconds, jittered) and decoded commands (whoami, cat /etc/passwd, "
        "curl upload) confirm command-and-control beaconing."
    )

    # Evidence
    st.subheader("Evidence")

    st.markdown("**Decoded commands:**")
    decoded = load_evidence_file("IR-2026-0147", "decoded-commands.txt")
    if decoded:
        st.code(decoded, language="text")
    else:
        st.info("decoded-commands.txt not found")

    st.markdown("**Host info:**")
    host_info = load_evidence_file("IR-2026-0147", "host-info.txt")
    if host_info:
        st.code(host_info, language="text")
    else:
        st.info("host-info.txt not found")

    # Event count from evidence
    events = load_all_events()
    st.subheader("Related Events")
    st.write(f"Total events loaded: **{len(events)}**")

    # Analyst notes
    st.subheader("Analyst Notes")
    if "investigation_notes" not in st.session_state:
        st.session_state["investigation_notes"] = ""

    notes = st.text_area(
        "Add your notes",
        value=st.session_state["investigation_notes"],
        height=150,
        placeholder="Example: Confirmed C2 beaconing. Interval is jittered 60-64s. Decoded commands confirm attacker control.",
    )
    if st.button("💾 Save Notes"):
        st.session_state["investigation_notes"] = notes
        st.success("✅ Notes saved for this session")

    # Status
    st.subheader("Update Investigation Status")
    status = st.selectbox(
        "Status",
        ["New", "Under Investigation", "Resolved", "False Positive"],
        index=1,
    )
    if st.button("Update Status"):
        st.success(f"✅ Status updated to: {status}")