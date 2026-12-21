# Optional workshop 3 • PCAP Lab 3.0

Start with the [student guide](Student_Guide.md) or [printable PDF](Student_Guide.pdf). Copy the [evidence sheet](Evidence_sheet.md) and check the [capture hashes](PCAPLab3_SHA256.txt).

Allow 90 minutes. Use a disposable Kali VM, a non-administrator account and only approved evidence. On a clean image install Python 3.11+, python3-docx, tshark, wireshark and graphviz. Decline live capture privileges. Use the system Python for this separate lab. Remove network adapters, shared folders, clipboard and drag-and-drop before introducing evidence. Take a clean snapshot.

From this directory run:

    python3 verify_lab.py
    python3 lab.py

Open the printed local URL inside the VM. Never expose this service externally. Try the seven practice frames, then use the Practice profile to open practice.pcap with TShark. Check the SHA-256 against the instructor manifest. A skipped TShark check means that external import is unverified. Read the capture in Wireshark with name resolution disabled. Do not recover objects, replay packets, or visit observed destinations.

1. **Integrity and scope (10 min).** Document the collection point, hash and UTC range. Explain the difference between wire bytes and a capture file size.
2. **Correlation (25 min).** Compare the IP and name diagrams. Cite the DNS and SYN frames supporting each hypothesis. Test whether a domain can be attributed to an attempt. Review retransmissions and timing.
3. **Independent checks (25 min).** Import practice-alerts.jsonl under Logs. Explain a frame conflict and a time-based candidate. Check the bidirectional five-tuple and ±1 second window. Explain how clock drift or concurrent traffic affects matching.
4. **Report (30 min).** Choose a workbook question and attach frames through Timeline. Record confidence and alternative explanations. Save the workbook and export Word or print to PDF with browser headers disabled. Compare one claim with Workshop 2's evidence standard. Keep raw exports inside the VM.

The app indexes selected metadata from uncompressed PCAP/PCAPNG up to 1 GiB. This cap is not a performance guarantee. Tables show 40 frames per page. Maps rank at most 16 relationships. Text fields are shortened and HTTP query strings omitted. Import existing Suricata EVE alerts or Zeek connection JSON Lines, up to 64 MiB. It does not run either engine. Full names and attribution may remain unknown.

The four additional prompts adapt Malware-Traffic-Analysis.net exercises from 2026-02-28, 2026-01-31, 2025-01-22 and 2024-11-26. No external captures are included. For those cases the instructor must stage reviewed material separately on read-only media and supply a digest. Follow the [source safety guidance](https://www.malware-traffic-analysis.net/about.html). Use the synthetic case by default.

Close the tab, stop the server with Ctrl+C and revert the disposable VM after approved submission. Saved metadata in ~/PCAPLab3-Cases remains sensitive until reset.
