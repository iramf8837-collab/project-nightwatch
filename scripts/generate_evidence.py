"""
generate_evidence.py
Generates simulated CSV logs for both scenarios (IR-2026-0147 and IR-2026-0148).
Story date: 2026-11-15
Capture date: 2026-12-29 (note in README)
"""

import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def write_csv(path, headers, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    print(f"[+] Wrote {path} ({len(rows)} rows)")

# ============================================================
# SCENARIO A — IR-2026-0147 (TRUE POSITIVE — C2 Beaconing)
# ============================================================

# --- System logs ---
system_a = [
    ["2026-11-15 03:44:12", "FIN-WS-047", "Service", "Windows Update service started", "INFO"],
    ["2026-11-15 03:45:30", "FIN-WS-047", "Process", "powershell.exe started (PID 4821)", "INFO"],
    ["2026-11-15 03:46:02", "FIN-WS-047", "Process", "python.exe started (PID 4903)", "WARNING"],
    ["2026-11-15 03:47:18", "FIN-WS-047", "Network", "Outbound connection to 203.0.113.88:80", "WARNING"],
    ["2026-11-15 03:47:22", "FIN-WS-047", "Network", "HTTP GET /api/v1/status?d=d2hvYW1p", "WARNING"],
    ["2026-11-15 03:48:24", "FIN-WS-047", "Network", "HTTP GET /api/v1/status?d=Y2F0IC9ldGMvcGFzc3dk", "WARNING"],
    ["2026-11-15 03:49:26", "FIN-WS-047", "Network", "HTTP GET /api/v1/status?d=Y3VybCBodHRwOi8vMjAzLjAuMTEzLjg4L3VwbG9hZA==", "WARNING"],
    ["2026-11-15 03:50:28", "FIN-WS-047", "Network", "HTTP GET /api/v1/status?d=d2hvYW1p", "WARNING"],
    ["2026-11-15 03:51:30", "FIN-WS-047", "Network", "HTTP GET /api/v1/status?d=Y2F0IC9ldGMvcGFzc3dk", "WARNING"],
    ["2026-11-15 03:52:32", "FIN-WS-047", "Network", "HTTP GET /api/v1/status?d=aXBjb25maWcgL2FsbA==", "WARNING"],
    ["2026-11-15 03:53:00", "FIN-WS-047", "Process", "python.exe exited (PID 4903)", "INFO"],
    ["2026-11-15 04:05:00", "FIN-WS-047", "System", "User session m.rehman locked (idle)", "INFO"],
]
write_csv(f"{BASE}/evidence/IR-2026-0147/system-logs.csv",
          ["timestamp", "host", "category", "message", "severity"], system_a)

# --- Authentication logs ---
auth_a = [
    ["2026-11-15 03:00:12", "FIN-WS-047", "SYSTEM", "LOGIN", "SUCCESS", "Local console"],
    ["2026-11-15 03:15:44", "FIN-WS-047", "m.rehman", "LOGIN", "SUCCESS", "Local console"],
    ["2026-11-15 03:30:00", "FIN-WS-047", "SYSTEM", "SCHEDULED_TASK", "SUCCESS", "Windows Update check"],
    ["2026-11-15 03:45:00", "FIN-WS-047", "m.rehman", "LOGIN", "FAILURE", "Wrong password (attempt 1/3)"],
    ["2026-11-15 03:47:02", "FIN-WS-047", "m.rehman", "LOGIN", "FAILURE", "Wrong password (attempt 2/3)"],
    ["2026-11-15 03:47:14", "FIN-WS-047", "m.rehman", "LOGIN", "SUCCESS", "Remote desktop from 10.10.4.99"],
    ["2026-11-15 04:20:00", "FIN-WS-047", "m.rehman", "LOGOUT", "SUCCESS", "RDP session ended"],
]
write_csv(f"{BASE}/evidence/IR-2026-0147/authentication-logs.csv",
          ["timestamp", "host", "user", "event", "result", "details"], auth_a)

# --- Security alerts ---
alerts_a = [
    ["2026-11-15 03:47:25", "FIN-WS-047", "IDS", "Periodic HTTP beacon detected", "HIGH", "6 requests to 203.0.113.88 within 6 minutes, interval ~62s, base64 payload"],
    ["2026-11-15 03:49:30", "FIN-WS-047", "IDS", "Base64-encoded URI parameter", "MEDIUM", "d= parameter contains base64 data"],
    ["2026-11-15 03:47:14", "FIN-WS-047", "AUTH", "RDP login from unusual source", "MEDIUM", "m.rehman RDP from 10.10.4.99"],
    ["2026-11-15 04:12:00", "SIEM", "CORRELATION", "Ticket IR-2026-0147 opened", "HIGH", "Analyst A. Siddiqui"],
]
write_csv(f"{BASE}/evidence/IR-2026-0147/security-alerts.csv",
          ["timestamp", "host", "source", "alert", "severity", "details"], alerts_a)

# ============================================================
# SCENARIO B — IR-2026-0148 (FALSE POSITIVE — Legitimate Backup)
# ============================================================

# --- System logs ---
system_b = [
    ["2026-11-15 02:55:00", "OPS-SRV-012", "Service", "cron started backup job (svc_backup)", "INFO"],
    ["2026-11-15 02:56:12", "OPS-SRV-012", "Process", "acme-backup-client started (PID 2210)", "INFO"],
    ["2026-11-15 03:00:05", "OPS-SRV-012", "Network", "Outbound connection to 198.51.100.25:8443", "INFO"],
    ["2026-11-15 03:00:07", "OPS-SRV-012", "Network", "POST /api/backup (backup_id=BK-20261115-01, size=1048576)", "INFO"],
    ["2026-11-15 03:05:08", "OPS-SRV-012", "Network", "POST /api/backup (backup_id=BK-20261115-02, size=1048576)", "INFO"],
    ["2026-11-15 03:10:09", "OPS-SRV-012", "Network", "POST /api/backup (backup_id=BK-20261115-03, size=1048576)", "INFO"],
    ["2026-11-15 03:11:00", "OPS-SRV-012", "Process", "acme-backup-client exited (PID 2210)", "INFO"],
    ["2026-11-15 03:12:00", "OPS-SRV-012", "Service", "cron backup job completed", "INFO"],
]
write_csv(f"{BASE}/evidence/IR-2026-0148/system-logs.csv",
          ["timestamp", "host", "category", "message", "severity"], system_b)

# --- Authentication logs ---
auth_b = [
    ["2026-11-15 02:50:00", "OPS-SRV-012", "svc_backup", "LOGIN", "SUCCESS", "Service account (cron)"],
    ["2026-11-15 02:55:00", "OPS-SRV-012", "svc_backup", "SCHEDULED_TASK", "SUCCESS", "Backup job start"],
    ["2026-11-15 03:00:00", "OPS-SRV-012", "svc_backup", "LOGIN", "SUCCESS", "Cron-triggered session"],
    ["2026-11-15 03:12:00", "OPS-SRV-012", "svc_backup", "LOGOUT", "SUCCESS", "Backup job complete"],
    ["2026-11-15 07:30:00", "OPS-SRV-012", "admin.jkhan", "LOGIN", "SUCCESS", "SSH from 10.10.4.50"],
]
write_csv(f"{BASE}/evidence/IR-2026-0148/authentication-logs.csv",
          ["timestamp", "host", "user", "event", "result", "details"], auth_b)

# --- Security alerts ---
alerts_b = [
    ["2026-11-15 03:01:10", "OPS-SRV-012", "IDS", "Large outbound POST detected", "MEDIUM", "POST to 198.51.100.25:8443, size ~1MB"],
    ["2026-11-15 03:06:10", "OPS-SRV-012", "IDS", "Repeated outbound POST", "MEDIUM", "Second POST to same destination, 300s interval"],
    ["2026-11-15 03:11:15", "OPS-SRV-012", "IDS", "Repeated outbound POST", "MEDIUM", "Third POST to same destination, 300s interval"],
    ["2026-11-15 04:30:00", "SIEM", "CORRELATION", "Ticket IR-2026-0148 opened", "MEDIUM", "Analyst A. Siddiqui"],
]
write_csv(f"{BASE}/evidence/IR-2026-0148/security-alerts.csv",
          ["timestamp", "host", "source", "alert", "severity", "details"], alerts_b)

print("\n=== Evidence generation complete ===")
print("Story date: 2026-11-15")
print("Capture date: 2026-12-29 (see README)")
