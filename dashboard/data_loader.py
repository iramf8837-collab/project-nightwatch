"""
PROJECT NIGHTWATCH - Data Loader
Reads all evidence and results files into a unified event list.
"""

import os
import csv
import json
from datetime import datetime
from config import RESULTS_DIR, EVIDENCE_DIR, LIVE_LOG


def _read_csv_safe(path):
    """Read CSV, return list of dicts. Handles missing/invalid gracefully."""
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return list(csv.DictReader(f))
    except Exception:
        return []


def load_live_alerts():
    """Read live-alerts.log — pipe-separated lines."""
    events = []
    if not os.path.exists(LIVE_LOG):
        return events
    try:
        with open(LIVE_LOG, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|", 4)
                if len(parts) == 5:
                    events.append({
                        "timestamp": parts[0],
                        "severity": parts[1],
                        "source": parts[2],
                        "message": parts[3],
                        "detail": parts[4],
                        "type": "LIVE",
                        "event_id": f"LIVE-{len(events)+1:04d}",
                    })
    except Exception:
        pass
    return events


def load_events_from_results():
    """Load all events from results/ CSVs + evidence CSVs."""
    events = []

    # Incident timeline A
    for row in _read_csv_safe(os.path.join(RESULTS_DIR, "incident-timeline-a.csv")):
        events.append({
            "timestamp": row.get("time_relative_sec", ""),
            "severity": "ALERT",
            "source": "IDS",
            "message": f"Beacon to {row.get('uri', '')}",
            "detail": f"payload={row.get('base64_payload', '')} interval={row.get('interval_sec', '')}s",
            "type": "BEACON",
            "event_id": f"BEACON-{len(events)+1:04d}",
        })

    # Incident timeline B
    for row in _read_csv_safe(os.path.join(RESULTS_DIR, "incident-timeline-b.csv")):
        events.append({
            "timestamp": row.get("time_relative_sec", ""),
            "severity": "INFO",
            "source": "BACKUP",
            "message": f"Backup POST to {row.get('uri', '')}",
            "detail": f"interval={row.get('interval_sec', '')}s",
            "type": "BACKUP",
            "event_id": f"BACKUP-{len(events)+1:04d}",
        })

    # Evidence authentication logs
    for ticket in ["IR-2026-0147", "IR-2026-0148"]:
        path = os.path.join(EVIDENCE_DIR, ticket, "authentication-logs.csv")
        for row in _read_csv_safe(path):
            sev = "ALERT" if row.get("result") == "FAILURE" else "INFO"
            events.append({
                "timestamp": row.get("timestamp", ""),
                "severity": sev,
                "source": "AUTH",
                "message": f"{row.get('user', '')} {row.get('event', '')}",
                "detail": f"{row.get('details', '')} | {row.get('host', '')}",
                "type": "AUTH",
                "event_id": f"AUTH-{len(events)+1:04d}",
            })

    return events


def load_all_events():
    """Unified event list: live alerts + results + evidence."""
    return load_live_alerts() + load_events_from_results()


def load_iocs():
    """Load IOCs from results/ioc-report-a.csv and b."""
    iocs = []
    for ticket, fname in [("IR-2026-0147", "ioc-report-a.csv"), ("IR-2026-0148", "ioc-report-b.csv")]:
        path = os.path.join(RESULTS_DIR, fname)
        for row in _read_csv_safe(path):
            iocs.append({
                "indicator": row.get("value", ""),
                "type": row.get("type", ""),
                "context": row.get("context", ""),
                "incident": ticket,
                "status": "Open",
                "source": fname,
            })
    return iocs


def load_comparison():
    """Load comparison table."""
    return _read_csv_safe(os.path.join(RESULTS_DIR, "comparison-table.csv"))


def load_evidence_file(ticket, filename):
    """Return raw text of an evidence file."""
    path = os.path.join(EVIDENCE_DIR, ticket, filename)
    if not os.path.exists(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()
    except Exception:
        return ""


def load_report_data():
    """Aggregate data for the report page."""
    events = load_all_events()
    iocs = load_iocs()
    comparison = load_comparison()
    return {
        "events": events,
        "iocs": iocs,
        "comparison": comparison,
        "total_events": len(events),
        "critical": len([e for e in events if e.get("severity") in ("ALERT", "CRITICAL", "HIGH")]),
        "warnings": len([e for e in events if e.get("severity") in ("WARN", "MEDIUM")]),
        "info": len([e for e in events if e.get("severity") in ("INFO", "LOW")]),
    }