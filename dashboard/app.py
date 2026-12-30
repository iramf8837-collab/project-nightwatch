"""
PROJECT NIGHTWATCH - Main Dashboard App
Run with: streamlit run dashboard/app.py
"""

import streamlit as st
import sys
import os
from datetime import datetime

# Make pages importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import APP_NAME, APP_SUBTITLE, COMPANY, INCIDENT_DATE, DEFAULT_REFRESH_MS
from data_loader import load_all_events, load_report_data, load_iocs
from detection import run_detections

try:
    from streamlit_autorefresh import st_autorefresh
    HAS_AUTOREFRESH = True
except ImportError:
    HAS_AUTOREFRESH = False

st.set_page_config(
    page_title=f"{APP_NAME} - {APP_SUBTITLE}",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==================== GLOBAL CSS ====================
st.markdown(
    """
    <style>
    .stApp { background-color: #0a0e17; }
    .block-container { padding-top: 1rem; padding-bottom: 1rem; }
    section[data-testid="stSidebar"] { background-color: #0f1420; border-right: 1px solid #1f2a3a; }

    .topbar {
        background: linear-gradient(90deg, #0f1420 0%, #1a1f2e 100%);
        border-bottom: 2px solid #ff4b4b;
        padding: 0.7rem 1.2rem;
        border-radius: 6px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
        color: #fff;
        font-family: 'Inter', sans-serif;
    }
    .topbar-title { font-size: 1.3rem; font-weight: bold; }
    .topbar-live { color: #00ff88; font-size: 0.85rem; }
    .topbar-time { color: #8899aa; font-size: 0.85rem; }

    .metric-card {
        background: #0f1420;
        border: 1px solid #1f2a3a;
        border-radius: 6px;
        padding: 1rem;
        text-align: center;
    }
    .metric-value { font-size: 2rem; font-weight: bold; color: #fff; margin: 0; }
    .metric-label { font-size: 0.72rem; color: #667788; text-transform: uppercase; letter-spacing: 1.2px; margin-top: 0.3rem; }

    .section-title {
        color: #ff4b4b;
        font-size: 0.85rem;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1.8px;
        margin: 1.2rem 0 0.6rem 0;
        border-bottom: 1px solid #1f2a3a;
        padding-bottom: 0.3rem;
    }

    .event-row {
        background: #0f1420;
        border-left: 4px solid #333;
        padding: 0.6rem 1rem;
        margin-bottom: 0.4rem;
        font-size: 0.85rem;
        color: #ccd6e0;
        border-radius: 3px;
    }
    .event-row.sev-ALERT { border-left-color: #ff4b4b; }
    .event-row.sev-WARN { border-left-color: #ffaa00; }
    .event-row.sev-INFO { border-left-color: #00ff88; }
        .event-row.sev-CRITICAL { border-left-color: #ff4b4b; }
    .event-row.sev-HIGH { border-left-color: #ff4b4b; }
    .event-row.sev-MEDIUM { border-left-color: #ffaa00; }
    .event-row.sev-LOW { border-left-color: #3399ff; }

    .verdict-box {
        background: #2d1b1b;
        border: 1px solid #ff4b4b;
        border-radius: 6px;
        padding: 0.8rem 1.2rem;
        color: #ff8888;
        margin-bottom: 1rem;
        font-weight: bold;
    }
    .verdict-box.benign {
        background: #1b2d22;
        border-color: #00ff88;
        color: #88ffaa;
    }

    .sidebar-brand {
        padding: 1rem 0.5rem;
        border-bottom: 1px solid #1f2a3a;
        margin-bottom: 0.5rem;
    }
    .sidebar-brand h2 { color: #fff; margin: 0; font-size: 1.2rem; }
    .sidebar-brand p { color: #667788; margin: 0.2rem 0 0 0; font-size: 0.75rem; }

    div.stButton > button {
        background: #ff4b4b;
        color: #fff;
        border: none;
        font-weight: bold;
        width: 100%;
    }
    div.stButton > button:hover { background: #ff6b6b; color: #fff; }

    .stTextInput input, .stSelectbox select, .stMultiSelect {
        background: #0f1420 !important;
        color: #fff !important;
    }
    h1, h2, h3, h4 { color: #fff !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==================== SIDEBAR ====================
with st.sidebar:
    st.markdown(
        f"""
        <div class="sidebar-brand">
            <h2>🛡️ {APP_NAME}</h2>
            <p>{APP_SUBTITLE}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Security Events",
            "Threat Detection",
            "Network Activity",
            "Investigation",
            "Incident Timeline",
            "Indicators of Compromise",
            "Reports",
            "Settings",
        ],
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.caption(f"**{COMPANY}**")
    st.caption(f"Incident: {INCIDENT_DATE}")

    # Auto-refresh
    if HAS_AUTOREFRESH:
        st_autorefresh(interval=DEFAULT_REFRESH_MS, key="global_refresh")

    st.markdown("---")
    if st.button("🔄 Refresh Now"):
        st.rerun()

# ==================== TOP BAR ====================
st.markdown(
    f"""
    <div class="topbar">
        <span class="topbar-title">🛡️ {APP_NAME}</span>
        <span class="topbar-live">● LIVE MONITORING</span>
        <span class="topbar-time">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================== PAGE ROUTING ====================
if page == "Overview":
    from pages.overview import render
    render()
elif page == "Security Events":
    from pages.events import render
    render()
elif page == "Threat Detection":
    from pages.threat_detection import render
    render()
elif page == "Network Activity":
    from pages.network import render
    render()
elif page == "Investigation":
    from pages.investigation import render
    render()
elif page == "Incident Timeline":
    from pages.timeline import render
    render()
elif page == "Indicators of Compromise":
    from pages.iocs import render
    render()
elif page == "Reports":
    from pages.reports import render
    render()
elif page == "Settings":
    from pages.settings import render
    render()