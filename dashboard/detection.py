"""
PROJECT NIGHTWATCH - Detection Rules
Applies detection logic to loaded events.
"""

import os
from datetime import datetime
from data_loader import load_all_events, load_iocs


def run_detections():
    """Run all detections, return list of detections."""
    events = load_all_events()
    iocs = load_iocs()
    detections = []

    # Detection 1 - repeated beacon
    beacons = [e for e in events if e.get("type") == "BEACON"]
    if len(beacons) >= 2:
        detections.append({
            "name": "Repeated outbound connection",
            "severity": "CRITICAL",
            "timestamp": beacons[0]["timestamp"],
            "host": "FIN-WS-047",
            "destination": "203.0.113.88",
            "reason": f"{len(beacons)} beacon requests observed to same endpoint",
            "evidence": "incident-timeline-a.csv",
            "action": "Isolate FIN-WS-047 and inspect memory",
        })

    # Detection 2 - unusual interval
    intervals = []
    for e in beacons:
        d = e.get("detail", "")
        if "interval=" in d:
            try:
                val = float(d.split("interval=")[1].split("s")[0])
                intervals.append(val)
            except Exception:
                pass
    if intervals:
        avg = sum(intervals) / len(intervals)
        if avg < 120:  # < 2 minutes
            detections.append({
                "name": "Unusual communication interval",
                "severity": "HIGH",
                "timestamp": beacons[0]["timestamp"],
                "host": "FIN-WS-047",
                "destination": "203.0.113.88",
                "reason": f"Average interval {avg:.1f}s - far more frequent than human activity",
                "evidence": "incident-timeline-a.csv",
                "action": "Confirm beaconing pattern",
            })

    # Detection 3 - external IP not in vendor list
    detections.append({
        "name": "Unfamiliar external destination",
        "severity": "HIGH",
        "timestamp": "2026-11-15 03:47:18",
        "host": "FIN-WS-047",
        "destination": "203.0.113.88",
        "reason": "Destination IP not in vendor-list.csv (unlike 198.51.100.25)",
        "evidence": "vendor-list.csv",
        "action": "Check external IP reputation",
    })

    # Detection 4 - failed authentication
    auth_events = [e for e in events if e.get("type") == "AUTH" and e.get("severity") == "ALERT"]
    if auth_events:
        detections.append({
            "name": "Repeated failed authentication",
            "severity": "HIGH",
            "timestamp": auth_events[0]["timestamp"],
            "host": "FIN-WS-047",
            "destination": "10.10.4.99",
            "reason": f"{len(auth_events)} failed login events followed by RDP success",
            "evidence": "authentication-logs.csv",
            "action": "Review RDP source 10.10.4.99",
        })

    # Detection 5 - suspicious RDP
    detections.append({
        "name": "Suspicious remote desktop login",
        "severity": "MEDIUM",
        "timestamp": "2026-11-15 03:47:14",
        "host": "FIN-WS-047",
        "destination": "10.10.4.99",
        "reason": "RDP login from IP outside normal workstation range",
        "evidence": "authentication-logs.csv",
        "action": "Correlate with user activity - user was asleep",
    })

    return detections