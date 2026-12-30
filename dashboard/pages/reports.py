"""Reports page"""
import streamlit as st
from datetime import datetime
from data_loader import load_report_data
from detection import run_detections


def render():
    st.title("Reports")
    st.caption("Generate and download investigation report")

    data = load_report_data()
    detections = run_detections()

    # Build report line by line (avoid f-string issues)
    lines = []
    lines.append("# PROJECT NIGHTWATCH - Investigation Report")
    lines.append("")
    lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("**Company:** Meezan Logistics (Pvt) Ltd")
    lines.append("**Incident Date:** 2026-11-15")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 1. Incident Overview")
    lines.append("")
    lines.append("Two alerts were raised on 2026-11-15:")
    lines.append("- IR-2026-0147 - FIN-WS-047 (10.10.4.47) - C2 beaconing")
    lines.append("- IR-2026-0148 - OPS-SRV-012 (10.10.4.12) - Backup traffic")
    lines.append("")
    lines.append("## 2. Investigation Objective")
    lines.append("")
    lines.append("Determine which alert is a true positive and which is a false positive.")
    lines.append("")
    lines.append("## 3. Detection Summary")
    lines.append("")
    if detections:
        for d in detections:
            lines.append(f"- **{d['severity']}**: {d['name']} - {d['reason']}")
    else:
        lines.append("No detections triggered.")
    lines.append("")
    lines.append("## 4. Evidence Collected")
    lines.append("")
    lines.append("- network-capture.pcap (both scenarios)")
    lines.append("- network-inventory.txt (nmap scan)")
    lines.append("- system-logs.csv")
    lines.append("- authentication-logs.csv")
    lines.append("- security-alerts.csv")
    lines.append("- decoded-commands.txt")
    lines.append("")
    lines.append("## 5. Analysis Methodology")
    lines.append("")
    lines.append("- Wireshark pcap analysis (interval, payload inspection)")
    lines.append("- CyberChef base64 decoding")
    lines.append("- Nmap port scanning")
    lines.append("- CSV log correlation")
    lines.append("- Vendor list verification")
    lines.append("")
    lines.append("## 6. Timeline")
    lines.append("")
    lines.append("See results/incident-timeline-a.csv and b.csv")
    lines.append("")
    lines.append("## 7. Indicators of Compromise")
    lines.append("")
    lines.append(f"Total IOCs: {len(data['iocs'])}")
    lines.append("")
    lines.append("## 8. Findings")
    lines.append("")
    lines.append("- IR-2026-0147 is a TRUE POSITIVE - active C2 beaconing")
    lines.append("- IR-2026-0148 is a FALSE POSITIVE - legitimate Acme Backup")
    lines.append("")
    lines.append("## 9. Impact Assessment")
    lines.append("")
    lines.append("If production: potential data breach, regulatory (GDPR/GLBA) notification.")
    lines.append("")
    lines.append("## 10. Recommendations")
    lines.append("")
    lines.append("- Isolate FIN-WS-047")
    lines.append("- Rotate m.rehman credentials")
    lines.append("- Review RDP source 10.10.4.99")
    lines.append("- Monitor for lateral movement")
    lines.append("")
    lines.append("## 11. Investigation Conclusion")
    lines.append("")
    lines.append("IR-2026-0147 is a confirmed C2 compromise. IR-2026-0148 is a false positive.")
    lines.append("")
    lines.append("The distinguishing signals:")
    lines.append("- Jittered intervals + base64 payloads = malicious beaconing")
    lines.append("- Exact 300s intervals + plaintext JSON + known vendor = legitimate backup")

    report = "\n".join(lines)

    st.markdown("### Report Preview")
    st.markdown(report)

    st.download_button(
        "📥 Download Report (Markdown)",
        data=report,
        file_name="nightwatch-report.md",
        mime="text/markdown",
    )