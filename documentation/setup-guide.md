# PROJECT NIGHTWATCH
## Setup and Installation Guide

This guide explains how to prepare and run PROJECT NIGHTWATCH on a Windows computer.

It is written for beginners. Follow the steps in order and check the expected results before moving forward.

---

## 1. What You Need

Before starting, make sure you have:

| Requirement | Purpose |
|---|---|
| Windows 10 or 11 | Operating system |
| Python 3.14 | Runs the project scripts |
| Visual Studio Code | Opens and manages project files |
| Wireshark | Examines network captures |
| TShark | Captures network packets |
| Nmap | Performs local network scans |
| PowerShell | Runs simulation scripts |
| Internet connection | Downloads required software and packages |

**Note:** Python 3.14 is the version reported as tested for this project. Other versions may work, but have not been confirmed here.

## 2. Prepare the Project Folder

1. Locate your PROJECT NIGHTWATCH folder.
2. Open Visual Studio Code.
3. Select **File → Open Folder**.
4. Select the main `PROJECT-NIGHTWATCH` folder.
5. Check that the following folders are present:

```text
PROJECT-NIGHTWATCH/
├── documentation/
├── evidence/
├── scripts/
├── results/
├── dashboard/
└── screenshots/
```

Keep the original folder structure because the Python scripts use these locations to read and write evidence.

## 3. Install Python

Python is used to generate simulated activity, analyse evidence and run the dashboard.

1. Open the official Python website.
2. Download Python 3.14 for Windows.
3. Run the installer.
4. Enable **Add Python to PATH** if the installer provides this option.
5. Complete installation.

Official website:

https://www.python.org/downloads/

### Verify installation

Open PowerShell and enter:

```powershell
python --version
```

Expected result:

```text
Python 3.14.x
```

The exact patch version may be different.

Also check pip:

```powershell
python -m pip --version
```

Pip is Python's package installer.

## 4. Install Wireshark and TShark

Wireshark is used to inspect network traffic.

TShark is the command-line version of Wireshark. It can capture packets and extract information without opening the graphical interface.

1. Visit the official Wireshark website.
2. Download the Windows installer.
3. Run the installer.
4. Follow the installation instructions.
5. Install the packet-capture components offered by the installer, including Npcap when required.
6. Complete the installation.

Official website:

https://www.wireshark.org/download.html

### Verify Wireshark

Open PowerShell:

```powershell
wireshark --version
```

### Verify TShark

```powershell
tshark --version
```

If Windows cannot find either command, check whether Wireshark was installed in its usual directory:

```text
C:\Program Files\Wireshark\
```

You can test TShark using its full path:

```powershell
& "C:\Program Files\Wireshark\tshark.exe" --version
```

### Check available capture interfaces

```powershell
tshark -D
```

This displays the network interfaces available for packet capture.

The loopback interface is used by NIGHTWATCH to observe local communication.

**Important:** Interface numbers can change between computers. Do not assume that the loopback interface is always number 7.

## 5. Install Nmap

Nmap is a network scanning tool. NIGHTWATCH uses it for a local scan to demonstrate basic service and port identification.

1. Visit the official Nmap website.
2. Download the Windows installer.
3. Run the installer.
4. Complete installation.

Official website:

https://nmap.org/download.html

### Verify installation

```powershell
nmap --version
```

If the command is not recognised, check the installation directory and PATH configuration.

**Important:** The existing investigation evidence records a scan against localhost (`127.0.0.1`). It should not be described as a scan of a separate company workstation or server.

## 6. Open the Project in PowerShell

Open PowerShell and move into your project directory.

Example:

```powershell
cd "D:\PROJECT-NIGHTWATCH"
```

Replace this example with the actual location of your folder.

Check the files:

```powershell
Get-ChildItem
```

You should see the project folders and documentation files.

## 7. Install Dashboard Dependencies

The dashboard uses Streamlit and pandas to display and process investigation data.

Open the dashboard folder:

```powershell
cd dashboard
```

Install the required packages:

```powershell
python -m pip install -r requirements.txt
```

This command reads the dependency list and installs the required Python packages.

After installation, check Streamlit:

```powershell
python -m streamlit --version
```

Return to the main project folder:

```powershell
cd ..
```

## 8. Understand the Simulation Components

NIGHTWATCH contains two local HTTP simulation scenarios.

| File | Purpose |
|---|---|
| `scripts/run_beacon_a.py` | Starts the local HTTP service for Scenario A |
| `scripts/simulate_attack_a.ps1` | Generates the Scenario A traffic |
| `scripts/run_backup_b.py` | Starts the local HTTP service for Scenario B |
| `scripts/simulate_backup_b.ps1` | Generates the Scenario B traffic |
| `scripts/generate_evidence.py` | Generates simulated investigation logs |
| `scripts/analyse_evidence.py` | Analyses captured network evidence |

These scripts are part of a controlled local educational simulation. They do not establish a real external C2 connection or a real attack.

## 9. Prepare the Evidence

Before running the analysis, check that the evidence folders contain their expected files:

```powershell
Get-ChildItem evidence\IR-2026-0147
Get-ChildItem evidence\IR-2026-0148
```

The folders should contain the relevant packet captures, logs and supporting information.

Check the results folder:

```powershell
Get-ChildItem results
```

The analysis outputs include:

- Incident timelines.
- IOC reports.
- Comparison table.
- Wireshark filter reference.

Do not delete existing evidence unless you have a backup. Some results are used by the dashboard.

## 10. Run the Evidence Analysis

The analysis script reads the existing packet captures and creates investigation results.

From the main project directory, run:

```powershell
python scripts\analyse_evidence.py
```

The script is expected to process the PCAP evidence and produce result files in the `results` folder.

After it finishes, check:

```powershell
Get-ChildItem results
```

Look for the incident timelines, IOC reports and comparison table.

If an error appears, check that:

- Python is installed correctly.
- TShark is available.
- Both PCAP files exist.
- The project folder structure has not changed.

## 11. Start the Dashboard

The dashboard provides a visual interface for reviewing the investigation.

From the main project folder, run:

```powershell
python -m streamlit run dashboard/app.py
```

Streamlit should start a local web server.

Open the local address displayed in PowerShell. The default is usually:

```text
http://localhost:8501
```

The NIGHTWATCH dashboard should appear in your browser.

### Dashboard sections

1. Overview
2. Security Events
3. Threat Detection
4. Network Activity
5. Investigation
6. Incident Timeline
7. Indicators of Compromise
8. Reports
9. Settings

The dashboard periodically reads local evidence and log files. This is file-based refreshing, not a live connection to a network monitoring system.

## 12. Common Problems and Solutions

### Problem: Python is not recognised

**Possible reason:** Python is not added to the Windows PATH.

**Solution:** Recheck Python installation and PATH settings. You can also try:

```powershell
py --version
```

### Problem: TShark is not recognised

**Possible reason:** Wireshark's installation directory is not in PATH.

**Solution:** Try the full executable path:

```powershell
& "C:\Program Files\Wireshark\tshark.exe" --version
```

### Problem: A Python module is missing

**Possible reason:** The required package has not been installed.

**Solution:** Install the dashboard requirements again:

```powershell
python -m pip install -r dashboard\requirements.txt
```

### Problem: Streamlit does not open

**Possible reason:** The dashboard command was run from the wrong folder or a dependency is missing.

**Solution:** Return to the main project folder and run:

```powershell
python -m streamlit run dashboard/app.py
```

Read the PowerShell error message if the dashboard still fails.

### Problem: Evidence files cannot be found

**Possible reason:** The project folders have been moved or renamed.

**Solution:** Check that the original folder structure is preserved and that the required files exist.

### Problem: Network interface number is different

**Possible reason:** Interface numbers vary between computers.

**Solution:** Use:

```powershell
tshark -D
```

Identify the appropriate loopback interface before using any capture configuration.

## 13. How to Stop the Dashboard

To stop the Streamlit application:

1. Return to the PowerShell window running the dashboard.
2. Press:

```text
Ctrl + C
```

The local dashboard server will stop.

## 14. Final Setup Checklist

Before presenting the project, check the following:

- [ ] Python is installed.
- [ ] Wireshark and TShark are available.
- [ ] Nmap is available.
- [ ] Dashboard dependencies are installed.
- [ ] Both evidence folders contain their required files.
- [ ] Analysis script runs successfully.
- [ ] Result files are available.
- [ ] Dashboard opens in the browser.
- [ ] All nine dashboard pages can be opened.
- [ ] Report download works.
- [ ] Screenshots are available for the presentation.

---

## Final Note

PROJECT NIGHTWATCH is an educational investigation lab using locally generated traffic and simulated investigation records.

The purpose of this setup is to reproduce the project environment and examine the evidence. It is not intended to connect to real attacker infrastructure or perform an actual security attack.