# Incident Scenario

## Company Background

**Meezan Logistics (Pvt) Ltd** is a mid-sized freight and logistics company based in Karachi, Pakistan. The company operates a small internal network with approximately 80 workstations and 6 servers. The IT team has a night-shift SOC analyst monitoring alerts from a basic IDS/SIEM setup.

## The Night Shift — 2026-11-15

At 04:12 PKT, night-shift analyst **A. Siddiqui** received two alerts within 18 minutes of each other:

### Alert 1 — IR-2026-0147
- **Time:** 04:12 PKT
- **Source:** IDS — "Periodic outbound HTTP beacon detected"
- **Host:** `FIN-WS-047` (10.10.4.47) — Finance workstation
- **User:** `m.rehman` (Finance department)
- **Destination:** `203.0.113.88` (external, unknown)
- **Initial observation:** HTTP GET requests every ~60 seconds with a `d=` parameter containing base64-looking data.

### Alert 2 — IR-2026-0148
- **Time:** 04:30 PKT
- **Source:** IDS — "Large outbound HTTPS POST detected"
- **Host:** `OPS-SRV-012` (10.10.4.12) — Operations server
- **User:** `svc_backup` (service account)
- **Destination:** `198.51.100.25` (external)
- **Initial observation:** HTTPS POST requests every ~5 minutes with large JSON payloads.

## Analyst Notes

A. Siddiqui isolated neither host pending investigation. Both alerts are currently **unconfirmed**.

The user `m.rehman` was contacted by phone at 04:20 PKT. He stated his computer "has been slow since yesterday" but had not noticed anything else. He was asleep at the time of the alert.

The service account `svc_backup` is managed by the IT operations team. No one was available to confirm its expected behavior at 04:30 PKT.

## Your Task

You are the day-shift analyst taking over at 08:00 PKT. Investigate both tickets using the provided evidence. Determine:

1. Which ticket is a **true positive** (real security incident)?
2. Which ticket is a **false positive** (legitimate activity)?
3. What evidence supports each conclusion?
4. What are the indicators of compromise (if any)?
5. What is the potential real-world impact?

**Do not assume either ticket is malicious. Let the evidence decide.**
