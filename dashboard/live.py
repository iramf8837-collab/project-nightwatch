"""
PROJECT NIGHTWATCH - Final Live Dashboard
Run with: streamlit run dashboard/live.py
"""

import streamlit as st
import os
from datetime import datetime

try:
    from streamlit_autorefresh import st_autorefresh
    HAS_AUTOREFRESH = True
except ImportError:
    HAS_AUTOREFRESH = False

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_FILE = os.path.join(BASE, "live-alerts.log")

st.set_page_config(
    page_title="PROJECT NIGHTWATCH",
    page_icon="🛡️",
    layout="wide",
)

if HAS_AUTOREFRESH:
    st_autorefresh(interval=2000, key="live_refresh")

# ==================== CSS ====================
st.markdown(
    """
    <style>
    .stApp { background-color: #f5f7fa; }
    .block-container { padding-top: 1rem; max-width: 1200px; }

    .header-box {
        background: #ffffff;
        padding: 1.2rem 1.8rem;
        border-radius: 12px;
        border-left: 6px solid #1a73e8;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
        margin-bottom: 1rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .header-box h1 { color: #1a1a1a; margin: 0; font-size: 1.6rem; }
    .header-box p { color: #666; margin: 0.3rem 0 0 0; font-size: 0.9rem; }
    .live-indicator {
        color: #188038;
        font-weight: bold;
        font-size: 0.9rem;
        text-align: right;
    }
    .live-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        background: #188038;
        border-radius: 50%;
        animation: pulse 1.5s infinite;
        margin-right: 4px;
    }
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(24, 128, 56, 0.6); }
        70% { box-shadow: 0 0 0 8px rgba(24, 128, 56, 0); }
        100% { box-shadow: 0 0 0 0 rgba(24, 128, 56, 0); }
    }

    .metric-card {
        background: #ffffff;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        text-align: center;
        border-top: 4px solid #ccc;
    }
    .metric-card.red { border-top-color: #d93025; }
    .metric-card.yellow { border-top-color: #f9ab00; }
    .metric-card.green { border-top-color: #188038; }
    .metric-card.blue { border-top-color: #1a73e8; }
    .metric-number { font-size: 2rem; font-weight: bold; color: #1a1a1a; margin: 0; }
    .metric-label { color: #666; font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px; margin-top: 0.2rem; }

    .ticket-card {
        background: #ffffff;
        padding: 1.3rem;
        border-radius: 12px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
        border-top: 5px solid #ccc;
        height: 100%;
    }
    .ticket-card.malicious { border-top-color: #d93025; }
    .ticket-card.benign { border-top-color: #188038; }
    .ticket-id { font-size: 1.2rem; font-weight: bold; color: #1a1a1a; }
    .ticket-verdict { font-size: 0.8rem; font-weight: bold; text-transform: uppercase; letter-spacing: 1px; margin-top: 0.3rem; }
    .ticket-verdict.malicious { color: #d93025; }
    .ticket-verdict.benign { color: #188038; }
    .ticket-detail { color: #444; margin-top: 0.6rem; font-size: 0.9rem; line-height: 1.5; }

    .verdict-banner {
        padding: 0.9rem 1.3rem;
        border-radius: 8px;
        margin: 1rem 0;
        font-weight: bold;
        font-size: 1rem;
    }
    .verdict-banner.malicious { background: #fce8e6; color: #d93025; border-left: 5px solid #d93025; }
    .verdict-banner.benign { background: #e6f4ea; color: #188038; border-left: 5px solid #188038; }

    .event-row {
        background: #ffffff;
        padding: 0.8rem 1.1rem;
        border-radius: 8px;
        margin-bottom: 0.5rem;
        border-left: 5px solid #ccc;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .event-row.ALERT { border-left-color: #d93025; }
    .event-row.WARN { border-left-color: #f9ab00; }
    .event-row.INFO { border-left-color: #188038; }
    .event-time { color: #666; font-size: 0.8rem; }
    .event-badge {
        display: inline-block;
        padding: 0.1rem 0.5rem;
        border-radius: 4px;
        font-size: 0.72rem;
        font-weight: bold;
        margin: 0 0.4rem;
    }
    .event-badge.ALERT { background: #fce8e6; color: #d93025; }
    .event-badge.WARN { background: #fef7e0; color: #b06000; }
    .event-badge.INFO { background: #e6f4ea; color: #188038; }
    .event-msg { font-weight: 600; color: #1a1a1a; font-size: 0.95rem; }
    .event-detail { color: #666; font-size: 0.82rem; margin-top: 0.25rem; }

    .section-title { color: #1a73e8; font-weight: bold; font-size: 1rem; margin-top: 1.2rem; margin-bottom: 0.6rem; }

    .how-to {
        background: #e8f0fe;
        padding: 0.8rem 1.2rem;
        border-radius: 8px;
        border-left: 4px solid #1a73e8;
        color: #1a1a1a;
        font-size: 0.88rem;
        margin-bottom: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==================== HEADER ====================
st.markdown(
    f"""
    <div class="header-box">
        <div>
            <h1>🛡️ PROJECT NIGHTWATCH</h1>
            <p>Live Security Alert Feed — Meezan Logistics (Pvt) Ltd | Incident: 2026-11-15</p>
        </div>
        <div class="live-indicator">
            <span class="live-dot"></span>LIVE<br>
            <span style="color:#666; font-size:0.78rem;">{datetime.now().strftime('%H:%M:%S')}</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================== HOW TO USE ====================
st.markdown(
    """
    <div class="how-to">
        <b>How to use this dashboard:</b> Start a simulation script (e.g. <code>simulate_attack_a.ps1</code>) —
        alerts will appear here automatically every 2 seconds. Use the filters below to narrow down events.
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================== TICKET CARDS ====================
col1, col2 = st.columns(2)
with col1:
    st.markdown(
        """
        <div class="ticket-card malicious">
            <div class="ticket-id">🔴 IR-2026-0147</div>
            <div class="ticket-verdict malicious">TRUE POSITIVE</div>
            <div class="ticket-detail">
                <b>Host:</b> FIN-WS-047<br>
                <b>User:</b> m.rehman<br>
                <b>What:</b> C2 beaconing with base64 commands<br>
                <b>Action:</b> Isolate the host
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """
        <div class="ticket-card benign">
            <div class="ticket-id">🟢 IR-2026-0148</div>
            <div class="ticket-verdict benign">FALSE POSITIVE</div>
            <div class="ticket-detail">
                <b>Host:</b> OPS-SRV-012<br>
                <b>User:</b> svc_backup<br>
                <b>What:</b> Legitimate Acme Backup<br>
                <b>Action:</b> No action needed
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==================== READ LOG ====================
if not os.path.exists(LOG_FILE):
    st.info("No alerts yet. Start a simulation script to see live alerts.")
    st.stop()

with open(LOG_FILE, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f.readlines() if line.strip()]

if not lines:
    st.info("Log file is empty. Start a simulation to see alerts.")
    st.stop()

parsed = []
for line in lines:
    parts = line.split("|", 4)
    if len(parts) == 5:
        parsed.append({
            "time": parts[0],
            "severity": parts[1],
            "source": parts[2],
            "message": parts[3],
            "detail": parts[4],
        })

n_alert = len([p for p in parsed if p["severity"] == "ALERT"])
n_warn = len([p for p in parsed if p["severity"] == "WARN"])
n_info = len([p for p in parsed if p["severity"] == "INFO"])

# ==================== METRIC CARDS ====================
m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(
        f"""
        <div class="metric-card red">
            <p class="metric-number">{n_alert}</p>
            <p class="metric-label">🔴 Alerts</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with m2:
    st.markdown(
        f"""
        <div class="metric-card yellow">
            <p class="metric-number">{n_warn}</p>
            <p class="metric-label">🟡 Warnings</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with m3:
    st.markdown(
        f"""
        <div class="metric-card green">
            <p class="metric-number">{n_info}</p>
            <p class="metric-label">🟢 Info</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with m4:
    st.markdown(
        f"""
        <div class="metric-card blue">
            <p class="metric-number">{len(parsed)}</p>
            <p class="metric-label">📊 Total</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==================== VERDICT ====================
if n_alert > 0:
    st.markdown(
        f"""
        <div class="verdict-banner malicious">
            🔴 MALICIOUS ACTIVITY DETECTED — {n_alert} C2 beacon alerts
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        """
        <div class="verdict-banner benign">
            🟢 NO MALICIOUS ACTIVITY — Only benign events
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==================== CONTROLS ====================
st.markdown('<div class="section-title">🔍 Filter Events</div>', unsafe_allow_html=True)
c1, c2, c3, c4 = st.columns([2, 2, 1, 1])
with c1:
    severity_filter = st.multiselect(
        "Severity",
        ["ALERT", "WARN", "INFO"],
        default=["ALERT", "WARN", "INFO"],
    )
with c2:
    search_query = st.text_input("Search", placeholder="whoami, 203.0.113.88, m.rehman...")
with c3:
    st.write("")
    st.write("")
    if st.button("🔄 Refresh"):
        st.rerun()
with c4:
    st.write("")
    st.write("")
    if st.button("🗑️ Clear Log"):
        open(LOG_FILE, "w").close()
        st.rerun()

# Apply filters
filtered = [p for p in parsed if p["severity"] in severity_filter]
if search_query:
    q = search_query.lower()
    filtered = [
        p for p in filtered
        if q in p["message"].lower() or q in p["detail"].lower() or q in p["source"].lower()
    ]

# ==================== EXPORT ====================
csv_lines = ["time,severity,source,message,detail"] + [
    f'"{p["time"]}","{p["severity"]}","{p["source"]}","{p["message"]}","{p["detail"]}"'
    for p in filtered
]
st.download_button(
    "📥 Export filtered alerts (CSV)",
    data="\n".join(csv_lines),
    file_name="nightwatch-alerts.csv",
    mime="text/csv",
)

# ==================== LIVE FEED ====================
st.markdown(f'<div class="section-title">📡 Live Event Feed — {len(filtered)} events</div>', unsafe_allow_html=True)

if not filtered:
    st.warning("No events match your filters.")
else:
    for p in reversed(filtered):
        sev = p["severity"]
        st.markdown(
            f"""
            <div class="event-row {sev}">
                <span class="event-time">{p["time"]}</span>
                <span class="event-badge {sev}">{sev}</span>
                <span class="event-msg">{p["source"]} — {p["message"]}</span>
                <div class="event-detail">{p["detail"]}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")
st.caption(f"Auto-refresh: {'smooth every 2s' if HAS_AUTOREFRESH else 'every 2s'} | Log: {LOG_FILE}")