# PROJECT NIGHTWATCH
## Complete Project Explanation
### A Beginner-Friendly Guide to Understanding the System

---

# 1. Introduction

PROJECT NIGHTWATCH is a cybersecurity investigation lab that demonstrates how a Security Operations Centre (SOC) analyst examines security alerts and determines whether activity is suspicious or legitimate.

A SOC is a team or department responsible for monitoring computer systems, identifying security threats and investigating unusual activity.

Imagine working as a junior SOC analyst.

One night, your monitoring system produces two alerts:

- A workstation is repeatedly communicating with an unfamiliar destination.
- A server is repeatedly sending data as part of a scheduled backup.

Both activities look unusual at first.

Your job is not simply to trust the alerts. You must investigate the available evidence and understand what is happening.

This is the main idea behind NIGHTWATCH.

# 2. What Are We Trying to Demonstrate?

The project focuses on five important cybersecurity concepts.

### 2.1 Network Monitoring

Network monitoring means observing communication between computers and services.

For example, when a computer opens a website, it sends network requests and receives responses.

NIGHTWATCH records local HTTP communication so that it can be examined later.

### 2.2 Security Event Investigation

A security event is an activity recorded by a computer system or monitoring tool.

Examples include:

- A user logging in.
- A failed authentication attempt.
- A process starting.
- A network connection being established.
- A security detection being triggered.

An analyst examines these events to understand whether something unusual happened.

### 2.3 C2-like Communication

C2 stands for Command and Control.

In cybersecurity, it describes communication between a compromised computer and infrastructure controlled by an attacker.

NIGHTWATCH demonstrates a harmless, simulated communication pattern resembling periodic C2 beaconing.

Beaconing means repeated communication at regular or nearly regular intervals.

In Scenario A, the simulated requests occur approximately every 62 seconds.

### 2.4 False Positives

A false positive happens when a detection system raises an alert for activity that is actually legitimate.

For example, a backup server may repeatedly send information to a backup service.

The traffic might look unusual, but the activity may be expected.

NIGHTWATCH uses Scenario B to demonstrate this investigation problem.

### 2.5 Evidence-Based Investigation

An analyst should not make conclusions based on one suspicious-looking detail.

Instead, different sources of evidence should be compared.

NIGHTWATCH combines:

- Network packet captures.
- System logs.
- Authentication logs.
- Security alerts.
- Host information.
- Network analysis results.

The purpose is to understand the complete situation before assigning an investigation verdict.

# 3. Understanding the Two Investigation Scenarios

## 3.1 Scenario A: IR-2026-0147

**Investigation type:** Simulated suspicious communication.

A fictional finance workstation named `FIN-WS-047` generates repeated HTTP GET requests.

The requests contain Base64-encoded strings.

The communication pattern is designed to resemble C2 beaconing.

### Important details

| Field | Scenario information |
|---|---|
| Incident ID | IR-2026-0147 |
| Hostname | FIN-WS-047 |
| User | m.rehman |
| Scenario IP | 10.10.4.47 |
| Scenario destination | 203.0.113.88 |
| Communication | HTTP GET |
| Approximate interval | 62 seconds |
| Investigation verdict | True positive for the simulated detection scenario |

### What does the analyst investigate?

The analyst examines:

1. Repeated network requests.
2. The time between requests.
3. Encoded information inside the requests.
4. The decoded text.
5. Related system and authentication logs.
6. Other indicators that support or weaken the suspicious-activity hypothesis.

### Why is it considered suspicious?

The combination of repeated communication, encoded payloads and suspicious-looking decoded content is consistent with the scenario's simulated C2 behaviour.

However, the evidence does not establish that a real computer was compromised.

The verdict applies to the controlled lab scenario.

## 3.2 Scenario B: IR-2026-0148

**Investigation type:** Simulated legitimate backup activity.

A fictional server named `OPS-SRV-012` repeatedly sends HTTP POST requests.

The requests are associated with a scheduled backup process.

### Important details

| Field | Scenario information |
|---|---|
| Incident ID | IR-2026-0148 |
| Hostname | OPS-SRV-012 |
| User | svc_backup |
| Scenario IP | 10.10.4.12 |
| Scenario destination | 198.51.100.25 |
| Communication | HTTP POST |
| Approximate interval | 300 seconds |
| Investigation verdict | False positive for the simulated alert |

### What does the analyst investigate?

The analyst examines:

1. The repeated backup communication.
2. The time between requests.
3. The JSON information inside the requests.
4. The documented backup service.
5. The host's fictional role.
6. The associated service account.

### Why is it treated as legitimate?

The activity matches the fictional backup scenario.

The repeated five-minute interval and structured JSON payload are consistent with the expected behaviour described in the lab.

The vendor identity is fictional, so it should not be presented as an independently verified real-world service.

# 4. Understanding the Project Architecture

NIGHTWATCH has two main parts:

**Part A: Evidence Generation and Analysis**

This part creates simulated activity, captures local network traffic and prepares investigation results.

**Part B: Security Investigation Dashboard**

This part reads the prepared evidence and presents it in an organised interface.

The overall workflow is:

```text
        SIMULATED NETWORK ACTIVITY
                   |
                   v
          LOCAL HTTP SERVICES
                   |
                   v
          TSHARK PACKET CAPTURE
                   |
                   v
             PCAP FILES
                   |
                   v
         PYTHON EVIDENCE ANALYSIS
                   |
                   v
        TIMELINES AND IOC REPORTS
                   |
                   v
          STREAMLIT DASHBOARD
                   |
                   v
        INVESTIGATION AND REPORT
```

Additional simulated CSV logs provide context for the investigation.

# 5. Understanding Each Project Component

## 5.1 Python Simulation Servers

Files:

- `scripts/run_beacon_a.py`
- `scripts/run_backup_b.py`

These Python files start local HTTP services.

An HTTP service receives requests from another program and sends responses.

Scenario A uses a local service on port 8080.

Scenario B uses a local service on port 8443.

The services allow the project to create controlled network traffic without contacting real external infrastructure.

## 5.2 PowerShell Simulation Scripts

Files:

- `scripts/simulate_attack_a.ps1`
- `scripts/simulate_backup_b.ps1`

PowerShell is a command-line environment and scripting language included with Windows.

These scripts generate the HTTP activity used in the scenarios.

They also write simulated alert information to the local alert log.

The traffic is harmless and generated inside the controlled lab environment.

## 5.3 Wireshark and TShark

Wireshark is a network protocol analyser.

It allows an analyst to inspect communication between applications and computers.

TShark is its command-line counterpart.

NIGHTWATCH uses TShark to record local network traffic.

The recorded traffic is saved in PCAP files.

### What is a PCAP file?

PCAP stands for Packet Capture.

It is a file containing recorded network packets.

A packet is a small unit of information transferred over a network.

A packet capture can contain information such as:

- Source and destination addresses.
- Communication timestamps.
- Network protocols.
- HTTP request information, where visible.
- Other packet metadata.

The project contains two packet captures:

- `evidence/IR-2026-0147/network-capture.pcap`
- `evidence/IR-2026-0148/network-capture.pcap`

These are actual captures of local loopback traffic.

The packet destination is `127.0.0.1`, which means the communication stays inside the same computer.

The fictional external IP addresses belong to the investigation scenario, not the actual packet destination fields.

## 5.4 Nmap

Nmap is a network scanning tool.

It can identify open ports and services on a computer.

A port is a communication endpoint used by an application or service.

For example, the lab uses local HTTP services on ports 8080 and 8443.

The existing Nmap evidence represents a scan of localhost.

It demonstrates basic scanning and service identification, not discovery of separate company computers.

## 5.5 CyberChef

CyberChef is a browser-based tool for processing and decoding data.

NIGHTWATCH uses it to decode Base64 strings found in the Scenario A HTTP request information.

### What is Base64?

Base64 is an encoding method that converts information into a text-friendly representation.

It is not encryption.

Encoding can make information less immediately readable, but anyone with the encoded value can decode it.

The decoded text is examined as evidence.

It does not prove that the represented commands were executed.

## 5.6 Python Evidence Generation

File:

`scripts/generate_evidence.py`

The project uses this script to generate simulated investigation records.

These include:

- System logs.
- Authentication logs.
- Security alert logs.

### What are logs?

Logs are records of activities performed by a system or application.

For example, an authentication log may record a successful or unsuccessful login attempt.

The logs in NIGHTWATCH are generated for the educational scenario. They are not original Windows Event Logs collected from a compromised computer.

## 5.7 Python Evidence Analysis

File:

`scripts/analyse_evidence.py`

This script processes the packet captures and produces investigation output.

Its responsibilities include:

- Extracting network request information.
- Reading packet timestamps.
- Calculating intervals between requests.
- Preparing incident timelines.
- Identifying relevant indicators.
- Creating comparison results.

The output is saved in the `results` directory.

### What is an incident timeline?

An incident timeline is an ordered record of events.

It helps an analyst understand when activities happened and how they relate to each other.

### What is an IOC?

IOC stands for Indicator of Compromise.

An IOC is a piece of information that may help identify suspicious activity.

Examples can include:

- An IP address.
- A domain name.
- A file hash.
- A suspicious URL.
- A username associated with an incident.

Not every unusual value is automatically proof of compromise.

# 6. Understanding the Detection Engine

File:

`dashboard/detection.py`

The detection engine contains five rules.

A detection rule is a condition that checks whether certain activity matches a pattern of interest.

The five rules are:

### Rule 1: Repeated Outbound Connection

Checks for repeated communication with the same endpoint.

### Rule 2: Unusual Communication Interval

Checks for communication occurring at unusually short intervals.

### Rule 3: Unfamiliar Destination

Checks whether a destination is missing from the available vendor information.

### Rule 4: Repeated Failed Authentication

Checks for multiple unsuccessful authentication events.

### Rule 5: Suspicious Remote Desktop Login

Checks for remote desktop login activity from an unusual source.

These rules are simplified educational examples.

They help demonstrate how detection logic can identify events that deserve further investigation.

A rule triggering does not automatically mean that an attack has occurred.

# 7. Understanding the Dashboard

The dashboard is developed using Streamlit.

Streamlit is a Python framework that allows developers to create interactive web applications.

NIGHTWATCH uses it to display investigation information.

The application contains nine pages.

## Page 1: Overview

Provides a summary of the available investigation information.

It includes event statistics, severity information, recent events and detection summaries.

## Page 2: Security Events

Displays collected security events.

The analyst can search, filter and export information.

## Page 3: Threat Detection

Displays the five detection rules and their associated information.

It also provides status-tracking controls.

## Page 4: Network Activity

Displays network-related events from the available data.

It allows the analyst to review beacon and backup activity together.

## Page 5: Investigation

Provides information about an incident.

It includes incident details, evidence information and analyst notes.

The notes are session-only and are not permanently saved.

## Page 6: Incident Timeline

Displays events in chronological order.

This makes it easier to understand the order and timing of activities.

## Page 7: Indicators of Compromise

Displays indicators collected for the investigations.

The analyst can search and export the available IOC information.

## Page 8: Reports

Displays the generated investigation report.

The current export format is Markdown.

PDF export is not implemented.

## Page 9: Settings

Displays configuration information, including the dashboard refresh interval and data sources.

### How does dashboard refreshing work?

The dashboard periodically checks local files for updated information.

Its refresh interval is two seconds.

This is file-based refreshing, not continuous network packet monitoring or a connection to a real SIEM.

# 8. Understanding How Data Moves Through NIGHTWATCH

Different components produce different types of information.

| Component | Input | Output |
|---|---|---|
| Local HTTP services | Simulation requests | HTTP responses |
| TShark | Local network traffic | PCAP files |
| Evidence generator | Scenario information | Simulated CSV logs |
| CyberChef | Encoded payload strings | Decoded text |
| Analysis script | PCAP files | Timelines and IOC reports |
| Detection engine | Loaded event information | Detection results |
| Data loader | Logs and result files | Dashboard data |
| Streamlit pages | Processed data | Visual investigation interface |
| Report generator | Investigation information | Markdown report |

The important idea is that the dashboard does not independently create all the investigation evidence.

It reads information prepared by the other project components.

# 9. Real Components vs Simulated Components

Understanding this difference is important when presenting NIGHTWATCH.

| Component | Classification |
|---|---|
| Local HTTP packet traffic | Real locally generated traffic |
| PCAP files | Actual local packet captures |
| Nmap output | Actual localhost scan output |
| Base64 decoding | Actual decoding of observed strings |
| System logs | Simulated |
| Authentication logs | Simulated |
| Security alert logs | Simulated |
| Company environment | Fictional |
| Hostnames | Fictional labels |
| External destination addresses | Scenario metadata |
| Backup vendor | Fictional |
| C2-like behaviour | Harmless simulation |

This distinction makes the investigation more transparent and prevents exaggerated technical claims.

# 10. What NIGHTWATCH Demonstrates Successfully

The project demonstrates several useful beginner-level cybersecurity concepts:

1. Creating controlled local network traffic.
2. Capturing packets using TShark.
3. Inspecting traffic using Wireshark.
4. Understanding HTTP communication.
5. Decoding Base64 data.
6. Generating investigation logs.
7. Analysing network timestamps.
8. Identifying communication patterns.
9. Creating simple detection rules.
10. Displaying evidence in a dashboard.
11. Comparing suspicious-looking and legitimate activity.
12. Preparing investigation documentation.

# 11. Project Limitations

NIGHTWATCH is a learning project, not a production security monitoring platform.

The following limitations apply:

- No real attacker infrastructure is contacted.
- No actual malware infection is demonstrated.
- No command execution is established by the captured text.
- No confirmed data exfiltration is demonstrated.
- No real external vendor is verified.
- Nmap scans localhost rather than separate company machines.
- System and authentication records are simulated.
- Dashboard updates use file polling.
- Investigation notes are not permanently stored.
- There is no real SIEM integration.
- The report generator does not currently provide PDF export.

# 12. Final Summary

PROJECT NIGHTWATCH demonstrates how a beginner security analyst can approach an investigation.

The project creates two controlled scenarios, collects local network evidence, generates supporting investigation records, analyses communication patterns and displays the results through a dashboard.

Its most important lesson is that an alert is a starting point for investigation, not a final conclusion.

A good analyst examines the evidence, understands its limitations and explains why a particular verdict was reached.

**PROJECT NIGHTWATCH: Observe. Investigate. Understand.**