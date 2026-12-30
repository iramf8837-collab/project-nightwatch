# Investigation Guide — PROJECT NIGHTWATCH

This is a learner-facing guide. It explains how to investigate without giving away the answer.

---

## Your Task

You are a security analyst at Meezan Logistics. Two alerts were raised on the night of 2026-11-15:

- **IR-2026-0147** — Periodic HTTP beacon from FIN-WS-047
- **IR-2026-0148** — Large outbound POST from OPS-SRV-012

One alert is a **true positive** (real suspicious activity). One is a **false positive** (legitimate activity).

Investigate both and determine which is which.

---

## Evidence Available

For each ticket, the `evidence\IR-2026-XXXX\` folder contains:

| File | What it shows |
|------|---------------|
| network-capture.pcap | Actual captured network packets (loopback) |
| network-inventory.txt | Nmap port scan of localhost |
| system-logs.csv | Simulated process and system events |
| authentication-logs.csv | Simulated login records |
| security-alerts.csv | Simulated IDS/SIEM alerts |
| host-info.txt | Host details (scenario label) |
| decoded-commands.txt (A only) | Base64 decoded strings |
| vendor-list.csv (B only) | Fictional vendor list |

**Important:** The pcaps contain loopback traffic (127.0.0.1). The external IPs (203.0.113.88, 198.51.100.25) are scenario metadata used in logs and decoded payloads. They are RFC 5737 documentation ranges and were never contacted.

---

## Suggested Investigation Steps

### 1. Start with the pcap (Wireshark)

Open each pcap in Wireshark. Try these filters:

- `http` — see all HTTP traffic
- `http.request` — see all requests
- `http.request.uri contains api` — for Scenario A
- `http.request.method == POST` — for Scenario B

**What to look for:**
- Is the traffic **periodic**? What is the interval?
- Is the interval **exact** or **jittered**?
- Is the payload **encoded** or **plaintext**?
- Is the destination a **known vendor** or unknown?

### 2. Decode payloads (CyberChef)

If payloads look encoded, open https://gchq.github.io/CyberChef/ and use "From Base64".

**What to look for:**
- Does decoding reveal **commands** (whoami, cat, curl)?
- Or does it reveal **legitimate data** (backup_id, status)?

**Note:** Decoded strings are **data observed in traffic**. No evidence confirms these commands were executed. They indicate attacker intent, not proof of compromise.

### 3. Check the logs (CSV files)

Open system-logs.csv, authentication-logs.csv, security-alerts.csv.

**What to look for:**
- Any **failed logins** followed by success?
- Any **unusual source IPs**?
- Do timestamps **match the pcap**?
- Is the user account a **human** or **service account**?

### 4. Check Nmap output

Open network-inventory.txt.

**What to look for:**
- What **services** are open?
- Does the host type match its role? (workstation vs server)
- Any **unusual services** on a workstation?

**Note:** Nmap scanned localhost (127.0.0.1). Hostnames FIN-WS-047 and OPS-SRV-012 are scenario labels.

### 5. Check vendor list (Scenario B)

Open vendor-list.csv.

**What to look for:**
- Is the destination IP in the vendor list?
- Is it a **known, documented** vendor?

**Note:** Acme Backup Solutions is a fictional vendor created for this lab.

### 6. Compare both scenarios

Use `results\comparison-table.csv` to see the distinguishing signals side by side.

---

## Questions to Answer

1. Which ticket is **true positive**?
2. Which ticket is **false positive**?
3. What is the **evidence** for each conclusion?
4. What are the **IOCs** (if any)?
5. What is the **real-world impact**?
6. What **couldn't you determine**?

---

## Tips

- **Don't assume** — one ticket looks suspicious but is benign
- **Compare** — the difference between them is the key
- **Document** — note what you checked, what you found, what you couldn't find
- **Be honest about gaps** — real investigations have loose ends
- **Separate data from intent** — decoded strings show intent, not execution

---

## Hints (use only if stuck)

<details>
<summary>Click to reveal hint 1</summary>
Look at the interval between requests. Is it exactly the same every time, or does it vary?
</details>

<details>
<summary>Click to reveal hint 2</summary>
Try decoding the d= parameter in Scenario A's requests. What do the decoded strings mean?
</details>

<details>
<summary>Click to reveal hint 3</summary>
Check vendor-list.csv in Scenario B. Does the destination IP belong to a known vendor?
</details>

<details>
<summary>Click to reveal hint 4</summary>
Look at authentication-logs.csv. Are there failed logins followed by a successful RDP login from an unusual IP?
</details>