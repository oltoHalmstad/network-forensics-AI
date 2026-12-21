# Getting started with PCAP Lab 3.0
Master’s programme in Network Forensics. Start with the short practice case, then complete the assigned investigation. Allow 90 minutes per real case.

## 1. Check your workspace
1. Use the disposable Kali VM your instructor prepared. Sign in as a regular user. Keep the network disconnected and leave shared folders, clipboard and drag-and-drop disabled. If the machine is connected, stop and tell your instructor.
2. Open a terminal in the folder containing lab.py, engine.py and practice.pcap. In the course repository this is labs/pcap. In the standalone student pack, open the app folder. Use the system Python outside the course notebook environment.
3. Run the following commands separately. Expect only the loopback interface and a successful lab check including TShark. A skipped TShark test means you may practise with the built-in example but must wait before opening real evidence.

```bash
ip -br link
python3 verify_lab.py
python3 lab.py
```

4. Keep the terminal open. If the browser does not open, copy the complete local address printed in the terminal into the VM browser. Use one tab. Keep the session address private.

## 2. Know when to stop
A capture can contain malicious content. Work only with instructor-approved evidence. Never replay traffic, export embedded objects, follow captured links, upload evidence to an AI service or disable security software. If a security alert appears, pause and notify the instructor.

## 3. What to hand in
For each assigned case, submit one reviewed PDF through the approved course channel. Include the case reference, capture hash, conclusions, UTC times, frame numbers, confidence and one competing explanation. Retain the original evidence and raw exports in the VM.

# Practice with seven packets
Allow 20 minutes. This exercise uses the synthetic files bundled with the application. You can complete it without downloading anything.

## 1. Open the example
1. Select Try seven practice frames. Read the brief and find the capture SHA-256. Run the command below and compare all 64 characters with the displayed value.

```bash
sha256sum practice.pcap
```

2. Choose New investigation, select Practice, then Open PCAP or PCAPNG. Choose practice.pcap. This second route uses TShark. Confirm seven frames in both cases. Continue in the second case.

## 2. Explain a relationship
3. On Overview, compare Traffic relationships with Names and endpoints. Identify the two names and the address they share. Open Timeline, choose DNS and note which frames contain replies.
4. Switch to SYN. Compare the three UTC times and source ports. A SYN starts an attempt. Look for evidence that the peer responded. Explain what you would need to associate a particular name with a connection.

## 3. Test the alert evidence
5. Open Logs, choose Import metadata and select practice-alerts.jsonl once. Expect three records. Compare the source and destination IPs, both ports, transport protocol and time. Which record conflicts with its frame reference? Why is a time match provisional?
6. In Workbook choose Find frames for one question. Check the question selector, then use Add beside a supporting packet. Return to Workbook, write a finding, choose a confidence level and save. Reload, select the same case ID and verify that the citation remains.

## 4. Check your first report
7. Open Report and choose Print / Save PDF. Turn off browser headers and footers. Confirm that the citation, both diagrams and your text appear. Tell your instructor if the printed output is incomplete.

# Workflow for every real case
Use the same workflow for Labs 1–4. The next four pages give the case-specific questions. Keep this page open while you work.

## First 10 minutes. Verify the input
1. Read the assigned case sheet. Use the uncompressed PCAP on the read-only course medium. In the evidence folder run the command below, replacing the example filename with the assigned file.

```bash
sha256sum "assigned-file.pcap"
```

2. Match the result to PCAPLab3_SHA256.txt or the independent manifest supplied by your instructor. Stop on a mismatch. Choose New investigation, select the correct dated card, then Open PCAP or PCAPNG. Check the displayed hash, frame count and UTC range. The card supplies a brief and does not verify the file.

## Minutes 10–35. Find a candidate host
3. Open Timeline. Search the address, UTC fragment or domain from the brief. Replace [.] with a normal dot only inside the local search. Select Search. Confirm the full address because partial matches are possible.
4. On Overview enter the candidate IP and choose Focus map & timeline. Check direction and destination ports. Reset before switching hosts. The maps show at most 16 relationships each. Missing edges do not prove absence.

## Minutes 35–65. Verify and cite
5. Open the same PCAP in Wireshark. Disable network name resolution. Under View, set Time Display Format to UTC Date and Time of Day. Enter one display filter at a time. Replace N with your frame number or stream number.

```bash
frame.number == N
tcp.stream eq N
```

6. Compare identity fields, endpoints and timing in the original frames. In Workbook choose Find frames for each answer. Reset any unwanted focus, search #N and select Add. Recheck the selected question. Use Remove to correct mistakes.

## Last 25 minutes. Write and review
7. Separate observations from interpretation. Cite at least one frame per factual claim where available. Mark missing evidence explicitly. Save, reopen the case and use the submission checklist on the final page.

# Lab 1. Easy As 123
28 February 2026. Choose Easy As 123. Expect 15,512 frames and a local network of 10.2.28.0/24.

## Question
Which workstation generated the activity associated with the reported NetSupport alert? How confidently can you connect the workstation to an account and a person?

## Investigation
1. Start near 19:55 UTC on 28 February. In Timeline search the remote endpoint from the brief. In Wireshark narrow the view with the filter below. Record the client IP and the earliest relevant frame you can justify.

```bash
ip.addr == 45.131.214.85 && tcp.port == 443
```

2. Compare the Ethernet source and destination on outbound and inbound packets. Explain whether the observed MAC could belong to a gateway. Exclude the domain controller using the network context.
3. Clear filters. Select Identity and look for the candidate workstation. Check both machine and user principals. In Wireshark try each filter separately.

```bash
dhcp.option.hostname
kerberos.CNameString
ntlmssp.auth.username
```

4. Check the account against the SAMR full-name field in Wireshark. This field is outside the app index. Inspect the surrounding account context. A name in one record does not establish who was at the keyboard.

```bash
samr.samr_UserInfo21.full_name
```

5. Enter the supporting frame number in Timeline as #N and attach it to the full-name question. Explain which field you examined in Wireshark. Use Insufficient evidence if you cannot corroborate it.

## Deliverable
Answer all six questions. Include one reason that an alert signature and port number alone cannot confirm remote control, and one additional source that could test that hypothesis.

# Lab 2. Lumma in the room-ah
31 January 2026. Choose Lumma in the room-ah. Expect 51,181 frames and a local network of 10.1.21.0/24.

## Question
Which domain appears in the HTTP request associated with the alert, and which host made the request?

## Investigation
1. Distinguish the publication date from the alert time. Start at 23:05 UTC on 27 January 2026. Search the remote IP in Timeline and review the surrounding packets in Wireshark.

```bash
ip.addr == 153.92.1.49 && tcp.port == 80
```

2. Select HTTP. Identify an outbound request and inspect its Host field. Record the exact frame, stream number and destination. Treat any displayed URL as text only.
3. Check earlier DNS traffic for the name. Verify the answer record owner, aliases and TTL before linking it to the later request. If no earlier answer appears, explain how caching or capture boundaries could account for it.

```bash
http.host
dns.flags.response == 1
```

4. Check the client against the LAN range. Compare several packets with the same Ethernet source. Use Identity and the Wireshark filters from Lab 1 to verify the hostname and user account independently.
5. Inspect the SAMR full-name field in Wireshark. Cite the frame and account context. Explain any unresolved conflict between the address, workstation and account.

## Deliverable
Answer all six questions. Include a short UTC timeline from the best available name evidence to the observed HTTP request. State what the request establishes and what would require endpoint evidence.

# Lab 3. Fake software site
22 January 2025. Choose Fake software site. Expect 39,427 frames and a local network of 10.1.17.0/24.

## Question
Can you distinguish a suspected imitation download site from later communication with possible control infrastructure?

## Investigation
1. On Overview identify active LAN clients and exclude known infrastructure from the brief. For each candidate, review names and endpoints. Choose a workstation and explain the choice.
2. Check Identity and confirm the candidate IP, observed MAC, hostname and user account in Wireshark. Record which evidence ties each field to the same host.
3. Review DNS, HTTP and TLS in time order. Look for names consistent with the software described in the brief. Compare spelling and timestamps. Do not visit any domain.

```bash
dns.qry.name
http.host
tls.handshake.extensions_server_name
```

4. Identify later outbound connections from that client. Use Repeated TCP attempts as a lead and inspect individual streams. Check whether retransmissions, updates or shared hosting could explain a pattern.

```bash
tcp.flags.syn == 1 && tcp.flags.ack == 0
```

5. Make a separate entry for each proposed control endpoint. Give the first relevant frame, UTC time, port, supporting observation and one reason for uncertainty. Distinguish a connection attempt from a session with return traffic.

## Deliverable
Answer all six questions. Present a timeline with at least two phases. Defang names and addresses in your narrative by replacing dots with [.] and review the automatically generated maps before submission.

# Lab 4. Nemotodes
26 November 2024. Choose Nemotodes. Expect 26,922 frames and a local network of 10.11.26.0/24.

## Question
Which alerts agree with the captured traffic, and what can you conclude about the affected client?

## Investigation
1. Check the PCAP hash and record the separate alert filename. Open the instructor-supplied TXT in an offline plain-text viewer with line numbers. The original alert report does not use the JSON Lines format required by Logs.
2. Choose two alerts. For each, copy the event identifier or line reference, UTC time, source and destination IPs, ports and protocol into your notes. If a field is missing, mark it unknown.
3. Search the client and remote addresses in Timeline. Review nearby frames in both directions. Compare the five connection fields and time in Wireshark. If a summary combines several events, avoid claiming a unique frame without supporting evidence.
4. Inspect the application protocol independently of the port. The filters below help locate requests. If the first gives no results, check the stream and intended decoding with your instructor.

```bash
http.request.method == "POST"
tcp.port == 443
```

5. Confirm the affected host and account using the identity checks from Lab 1. Compare earlier browsing with later connections. Separate likely delivery infrastructure from other endpoints.
6. Include a binary hash only if your instructor supplied one with provenance. The PCAP digest identifies the capture. Never recover a binary to fill this field.

## Deliverable
Write a brief executive summary, victim details and a defanged indicator list. Include both alert comparisons, their confidence and any conflict. Attach supporting frames and reference the alert lines in the written answer.

# Submission and troubleshooting
Complete this page for every assigned case. Keep the source capture unchanged.

## Before you submit
1. Check the case ID, analyst reference, SHA-256 and UTC date. Make sure the workbook answers the assigned questions. Include how you verified each identity field.
2. Review one citation from each major conclusion in the original PCAP. Write down what the frame shows and what it cannot establish. State one competing explanation and the next source you would request.
3. Save the workbook. Choose Report and print to PDF with browser headers and footers disabled. Review every page. Automatic maps, cited rows and exported Word or JSON files can contain raw indicators and names. Follow the instructor’s redaction and transfer instructions. Request an in-VM review if safe transfer is unavailable.
4. Use a filename such as Lab02_Team07.pdf. Keep PCAPs, alerts, raw JSON and VM files out of submissions. If you used an approved AI tool, describe its role and how you checked the result. Never send evidence to an external service.

## If something goes wrong
5. If the page will not open, check that the terminal is running. Restart with python3 lab.py and use the new local URL. Reopen the saved investigation using its case ID.
6. If the timeline looks empty, use Reset, remove the IP focus and check the time in UTC. If the field is outside the index, verify it in Wireshark and cite #N.
7. For failed imports, wrong frame counts or missing tools, stop and tell the instructor. Note the profile, application version and sanitised error. Keep the machine offline.

## Close the session
8. Ask the instructor to confirm receipt before reset. Close the browser tab and press Ctrl+C in the terminal. The instructor will restore the clean snapshot. Do not reconnect the evidence VM.
