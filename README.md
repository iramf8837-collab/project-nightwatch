# PROJECT NIGHTWATCH
### A Mini Security Operations Centre (SOC) Investigation Lab

**Project Type:** Cybersecurity Investigation and Monitoring  
**Environment:** Windows 10/11  
**Dashboard:** Streamlit  
**Project Focus:** Network Traffic Analysis, Security Monitoring and Incident Investigation

---

## 1. Introduction

PROJECT NIGHTWATCH is a beginner-friendly cybersecurity investigation lab designed to demonstrate how a security analyst investigates suspicious network activity.

The project uses two simulated security incidents:

- **Incident IR-2026-0147:** Suspicious communication resembling Command and Control (C2) beaconing.
- **Incident IR-2026-0148:** Legitimate-looking backup communication that triggers a security alert.

The main purpose is to investigate both incidents, examine their evidence, and understand why one activity is considered suspicious while the other is treated as a false positive.

The project includes network packet captures, simulated security logs, Python-based analysis, and a multi-page Streamlit dashboard.

## 2. Project Objectives

The main objectives are to:

- Understand basic Security Operations Centre (SOC) investigation workflows.
- Capture and examine network traffic.
- Identify repeated communication patterns.
- Understand encoded data using Base64 decoding.
- Examine security events and authentication logs.
- Identify indicators that may be relevant to an investigation.
- Compare suspicious and legitimate network activity.
- Display investigation results through a dashboard.
- Generate an investigation report.

## 3. Understanding the Two Incidents

### Incident A: IR-2026-0147

**Classification:** Simulated suspicious activity

A fictional finance workstation, identified as `FIN-WS-047`, generates repeated HTTP requests at approximately 62-second intervals.

The requests contain Base64-encoded text.

During the investigation, the encoded strings are decoded to examine their contents. The communication pattern and payload content are consistent with the simulated C2 scenario.

**Important:** The decoded text is evidence of content observed in network traffic. It does not prove that the commands were executed or that a real computer was compromised.

### Incident B: IR-2026-0148

**Classification:** Simulated benign activity / false positive

A fictional backup server, identified as `OPS-SRV-012`, generates HTTP POST requests at approximately five-minute intervals.

The requests contain structured JSON information associated with a fictional backup service.

The activity is designed to demonstrate how legitimate scheduled communication can trigger an alert and require further investigation.

**Important:** The vendor identity and backup environment are fictional components of this lab.

## 4. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Runs simulation, analysis and dashboard components |
| PowerShell | Runs the Windows-based traffic simulation scripts |
| Wireshark | Examines captured network traffic |
| TShark | Captures and extracts network packet information |
| Nmap | Performs a local network service and port scan |
| CyberChef | Decodes Base64-encoded text |
| Streamlit | Runs the investigation dashboard |
| pandas | Reads and processes CSV data |

## 5. Project Structure

```text
PROJECT-NIGHTWATCH/
│
├── README.md
├── SETUP_GUIDE.md
├── DEMO_GUIDE.md
├── live-alerts.log
│
├── documentation/
│   ├── scenario.md
│   ├── setup-guide.md
│   ├── investigation.md
│   ├── investigation-notes.md
│   └── final-report.md
│
├── evidence/
│   ├── IR-2026-0147/
│   └── IR-2026-0148/
│
├── scripts/
│   ├── run_beacon_a.py
│   ├── simulate_attack_a.ps1
│   ├── run_backup_b.py
│   ├── simulate_backup_b.ps1
│   ├── generate_evidence.py
│   └── analyse_evidence.py
│
├── results/
│   ├── incident-timeline-a.csv
│   ├── incident-timeline-b.csv
│   ├── ioc-report-a.csv
│   ├── ioc-report-b.csv
│   ├── comparison-table.csv
│   └── wireshark-filters.txt
│
├── dashboard/
│   ├── app.py
│   ├── config.py
│   ├── data_loader.py
│   ├── detection.py
│   ├── requirements.txt
│   │
│   └── pages/
│       ├── overview.py
│       ├── events.py
│       ├── threat_detection.py
│       ├── network.py
│       ├── investigation.py
│       ├── timeline.py
│       ├── iocs.py
│       ├── reports.py
│       └── settings.py
│
└── screenshots/
```

## 6. How the Project Works

The project follows an investigation workflow.

### Step 1: Generate simulated network activity

Python servers and PowerShell scripts create two different types of local HTTP traffic.

One represents periodic suspicious-looking communication, while the other represents scheduled backup activity.

### Step 2: Capture network traffic

TShark records the network packets and saves them in PCAP files.

A PCAP file is a record of network packets that can later be examined in Wireshark.

### Step 3: Generate investigation logs

The Python evidence-generation script creates simulated system, authentication and security alert logs.

These logs provide additional context for the investigation.

### Step 4: Analyse the evidence

The Python analysis script extracts information from the packet captures and generates investigation results, including communication timelines and IOC reports.

### Step 5: Apply detection rules

The dashboard uses detection rules to identify patterns such as repeated communication, unusual intervals and failed authentication attempts.

### Step 6: Review the dashboard

The Streamlit dashboard brings the collected information together in one interface.

The analyst can review events, detection results, timelines, investigation information and indicators.

### Step 7: Generate a report

The report page creates a downloadable Markdown investigation report.

## 7. Dashboard Features

The dashboard contains nine sections:

| Page | Description |
|---|---|
| Overview | Displays investigation statistics and recent events |
| Security Events | Allows users to search and filter security events |
| Threat Detection | Displays detection rules and their results |
| Network Activity | Displays network-related events |
| Investigation | Provides incident information and analyst notes |
| Incident Timeline | Displays events in chronological order |
| Indicators of Compromise | Displays investigation indicators |
| Reports | Generates downloadable investigation reports |
| Settings | Displays dashboard configuration information |

The dashboard refreshes its data periodically by reading local files. It does not connect to a real-time SIEM or network monitoring system.

## 8. Evidence and Investigation Results

The project contains evidence for both investigation scenarios.

Evidence includes:

- Network packet capture files (`.pcap`).
- Network scan output.
- System activity logs.
- Authentication logs.
- Security alert logs.
- Host information.
- Decoded payload information.
- Investigation timelines.
- IOC reports.

The packet captures contain actual locally captured network traffic. However, the host identities, external IP addresses and company scenario are fictional investigation metadata.

The external addresses used in the scenario are documentation-only IP ranges and are not actual remote servers contacted by the lab.

## 9. Important Technical Limitations

PROJECT NIGHTWATCH is an educational simulation, not a production SOC platform.

The following limitations should be understood:

- The network activity is simulated locally.
- The system, authentication and security logs are generated for the scenario.
- The external IP addresses are fictional metadata.
- Nmap scans were performed against localhost, not separate company computers.
- Decoded payload text does not establish command execution.
- The dashboard uses local file polling rather than live network streaming.
- Investigation notes are not permanently saved.
- PDF report export is not implemented.
- No real SIEM integration is included.
- The project does not establish a real-world malware infection or data exfiltration incident.

## 10. Learning Outcomes

This project provides practical exposure to:

- Network traffic inspection.
- Packet capture analysis.
- Basic security event investigation.
- Base64 decoding.
- IOC identification.
- Network communication pattern analysis.
- False-positive investigation.
- Basic detection-rule concepts.
- Security dashboard development.
- Incident documentation and reporting.

## 11. Conclusion

PROJECT NIGHTWATCH demonstrates a simplified security investigation workflow using simulated incidents and locally collected network evidence.

By investigating both suspicious-looking communication and legitimate backup activity, the project highlights an important part of cybersecurity analysis: security alerts must be examined and supported by evidence before reaching a conclusion.

The project is intended for educational use and beginner-level SOC investigation practice.