# Setup Guide — PROJECT NIGHTWATCH

This guide explains how to reproduce the entire lab from scratch.

## Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| Python | 3.10+ | Run servers, generate logs, analyse evidence |
| Wireshark / tshark | 4.x | Capture and analyse network traffic |
| Nmap | 7.x | Port scan and host fingerprint |
| CyberChef | Web | Decode base64 payloads |
| VS Code | Any | Edit files (optional) |

### Verify tools are installed

```powershell
python --version
tshark --version
nmap --version
Known installation notes
Wireshark may install to a non-default path (e.g., D:\Tools\Wireshark). If tshark is "not recognized", add the install folder to PATH or run with full path.

Npcap (bundled with Wireshark) must be installed with "Support loopback traffic" checked — needed for loopback capture.

Find loopback interface number:
powershell
tshark -D
Look for Adapter for loopback traffic capture (e.g., interface #7).

Folder Structure
text
PROJECT_NIGHTWATCH/
├── README.md
├── documentation/
│   ├── scenario.md
│   ├── setup-guide.md
│   ├── investigation.md
│   ├── investigation-notes.md
│   └── final-report.md
├── evidence/
│   ├── IR-2026-0147/
│   └── IR-2026-0148/
├── scripts/
│   ├── run_beacon_a.py
│   ├── simulate_attack_a.ps1
│   ├── run_backup_b.py
│   ├── simulate_backup_b.ps1
│   ├── generate_evidence.py
│   └── analyse_evidence.py
├── results/
│   ├── incident-timeline-a.csv
│   ├── incident-timeline-b.csv
│   ├── ioc-report-a.csv
│   ├── ioc-report-b.csv
│   ├── comparison-table.csv
│   └── wireshark-filters.txt
└── screenshots/
Reproduction Steps
Step 1 — Generate CSV logs
powershell
python scripts\generate_evidence.py
Creates 6 CSV files in evidence/IR-2026-0147/ and evidence/IR-2026-0148/.

Step 2 — Capture Scenario A pcap
Open 3 PowerShell windows, navigate to project in each.

Terminal 1 — C2 server:

powershell
python scripts\run_beacon_a.py
Terminal 2 — tshark capture (interface #7, port 8080):

powershell
tshark -i 7 -f "tcp port 8080" -w evidence\IR-2026-0147\network-capture.pcap
Terminal 3 — traffic simulation:

powershell
powershell -ExecutionPolicy Bypass -File scripts\simulate_attack_a.ps1
Wait ~10 minutes for === Simulation complete ===. Then Ctrl+C in Terminal 2, then Terminal 1.

Step 3 — Capture Scenario B pcap
Same 3-terminal flow, different port.

Terminal 1 — backup server:

powershell
python scripts\run_backup_b.py
Terminal 2 — tshark capture (port 8443):

powershell
tshark -i 7 -f "tcp port 8443" -w evidence\IR-2026-0148\network-capture.pcap
Terminal 3 — backup simulation:

powershell
powershell -ExecutionPolicy Bypass -File scripts\simulate_backup_b.ps1
Wait ~15 minutes for === Simulation complete ===. Then Ctrl+C in Terminal 2, then Terminal 1.

Step 4 — Run Nmap scans
powershell
nmap -sV -p 22,80,443,445,8080 127.0.0.1 | Out-File evidence\IR-2026-0147\network-inventory.txt
nmap -sV -p 22,80,443,8443 127.0.0.1 | Out-File evidence\IR-2026-0148\network-inventory.txt
Step 5 — Analyse evidence
powershell
python scripts\analyse_evidence.py
Creates 5 CSV files in results/.

Step 6 — Investigate
Open both pcaps in Wireshark

A filter: http.request.uri contains api/v1/status

B filter: http.request.method == POST

Decode base64 in CyberChef

Review CSV logs

Compare signals in results/comparison-table.csv

Verification Checklist
Check	Expected
evidence\IR-2026-0147\network-capture.pcap	~17 KB, ~169 frames
evidence\IR-2026-0148\network-capture.pcap	~6.7 KB, ~58 frames
results\incident-timeline-a.csv	12 rows
results\incident-timeline-b.csv	3 rows
results\comparison-table.csv	10 rows
Troubleshooting
Problem	Fix
tshark not recognized	Add install folder to PATH
Loopback interface missing	Reinstall Npcap with loopback support
Simulation prints nothing	Check script file is not empty
pcap has 0 frames	Ensure server was running before simulation
analyse_evidence.py shows 0 rows	Check TSHARK path in script
Notes
All traffic is on loopback (127.0.0.1) — no external systems contacted.

External IPs (203.0.113.88, 198.51.100.25) are RFC 5737 documentation ranges — safe and fictional.

CSV logs use story date 2026-11-15. Pcaps were captured on 2026-12-29 for reproducibility.