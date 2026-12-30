"""
PROJECT NIGHTWATCH - Configuration
"""

import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS_DIR = os.path.join(BASE_DIR, "results")
EVIDENCE_DIR = os.path.join(BASE_DIR, "evidence")
LIVE_LOG = os.path.join(BASE_DIR, "live-alerts.log")

# App metadata
APP_NAME = "NIGHTWATCH"
APP_SUBTITLE = "Security Operations Centre"
COMPANY = "Meezan Logistics (Pvt) Ltd"
INCIDENT_DATE = "2026-11-15"

# Refresh
DEFAULT_REFRESH_MS = 2000

# Severity color map
SEVERITY_COLORS = {
    "CRITICAL": "#ff4b4b",
    "HIGH": "#ff4b4b",
    "ALERT": "#ff4b4b",
    "MEDIUM": "#ffaa00",
    "WARN": "#ffaa00",
    "LOW": "#3399ff",
    "INFO": "#00ff88",
}
