# Self-contained prompt: CSA0703 Computer Networks Assignment 1

Copy everything between PROMPT START and PROMPT END into a document-generation assistant. It contains the assignment facts, task requirements, calculations, evidence rules and Word formatting preferences.

---

## PROMPT START

Create a complete, technically accurate, editable Microsoft Word report (.docx) for the assignment below. Answer every sub-question and every alternative-concept analysis. Preserve the task numbering, terminology, order and marks. Do not omit any code exercise.

# Student and course information

- Student: J. RAKSAKANTH
- Institution: Saveetha Institute of Medical and Technical Sciences (SIMATS)
- Programme: B.Tech, Computer Science and Engineering
- Course: CSA0703 – Computer Networks
- Assignment: Assignment 1 – CO1
- Topic: Physical Layer & Communication Basics
- Total: 50 marks; Part A: 25; Part B: 25
- Register number: leave a clearly labelled blank; never invent it.
- Submission date: leave blank unless supplied.
- GitHub repository: https://github.com/suriyakalajai-tech/CSA0703---COMPUTER-NETWORKS

# Required Word formatting

Use Times New Roman throughout. Body text must be 12 pt, black and justified (Ctrl+J). Use A4 paper, approximately 1-inch margins, 1.15 line spacing and modest paragraph spacing. Centre the cover-page title in bold 16–18 pt. Use black bold headings (main headings about 14 pt, subheadings about 12 pt). Keep tables readable with clear borders and repeated header rows. Use Consolas 9–10 pt for code, preserve indentation and use subtle light-grey code shading if available. Show equations with substitutions, units and final answers. Include page numbers in the footer. Use restrained academic/engineering styling: no decorative templates, gradients, bright colours or unnecessary icons. Include diagrams only where they materially clarify the network; use clean, labelled, black-and-white engineering diagrams. Ensure no table or code block is clipped and the document remains editable.

# Evidence integrity rules — mandatory

1. Do not fabricate live measurements, IP/MAC addresses, Wi-Fi signal strength, RTT, packet loss, throughput, traceroute hops, link negotiation, screenshots, Packet Tracer observations, Wireshark captures, software versions or native .pkt files.
2. Distinguish case-study facts, calculated values, assumptions, researched values, simulated results and actual measured results.
3. If the student's Windows computer, a second iperf3 endpoint or Packet Tracer project is unavailable, mark the relevant field “Student evidence required — not collected” and provide exact instructions, command templates and tables for completion. Do not claim a test passed unless an actual output is supplied.
4. The sample RTT array and expected output below are programming exercise data, not the student's actual network measurements.
5. Do not describe a proposed simulation as already executed. Do not claim a .pkt file or screenshots exist unless supplied.
6. Never describe internet speed-test output as a local iperf3 measurement.
7. Cite reliable, verifiable technical references in IEEE style. Appropriate source types include IEEE Ethernet/WLAN standards, IETF RFCs, ISO/IEC OSI references, Cisco technical documentation, Python documentation and vendor datasheets. Do not invent titles, dates, DOIs or URLs.
8. Keep addressing, VLANs, topology, speeds, calculations and recommendations consistent throughout.
9. Do not include commentary about how the report was generated or claim that unsupported work was performed.

# Case study

A university campus in Chennai has an administration block, engineering block, library, digital-learning centre and two student hostels. The network serves 600 wired desktop computers, 250 wireless devices during peak hours, printers, laboratory systems, servers and access points. The administration block and data centre are approximately 500 m apart; the library is 300 m from the data centre; hostels connect through campus distribution links. The university plans to expand laboratories and introduce 5G-enabled learning and monitoring applications. Users report slow evening file transfers, intermittent Wi-Fi in crowded areas and occasional communication loss between buildings.

The assignment progression is: Identify → Calculate → Compare → Design → Configure → Measure → Evaluate.

# PART A — DESIGN (25 marks)

## A1 — Understand the network and communication requirements (7 marks)

### A1.1 Network components (3)
Identify and classify end devices and intermediary devices. Explain NICs, switches, routers, wireless access points, transmission links and network software. Trace a student accessing a campus-server file from the application request through protocol encapsulation, NIC transmission, switching/routing, server receipt and response. Recommend suitable equipment for a laboratory LAN connected to the campus backbone.

### A1.2 Network and connection classification (2)
Explain PAN, LAN, MAN and WAN by coverage and ownership; classify the campus network accurately. Distinguish point-to-point from multipoint connections. Compare wired and wireless access for library, laboratories and hostels using mobility, bandwidth, reliability, installation cost and user density. Recommend access for each location.

### A1.3 Link capacity (2)
A laboratory has 40 systems, each active system offers 3 Mbps, and 70% are simultaneously active.
- Active systems = 40 × 0.70 = 28.
- Offered load = 28 × 3 Mbps = 84 Mbps.
- At a maximum 70% utilisation, a 100-Mbps link supports 70 Mbps, so it is inadequate.
- Minimum nominal link capacity = 84 / 0.70 = 120 Mbps.
- Recommend a practical standard Ethernet uplink, normally 1 Gbps, with headroom.
Alternative: 28 systems share a 100-Mbps hub segment equally: idealised average = 100 / 28 = 3.57 Mbps per active system before overhead and contention. Explain shared bandwidth, collision domains and simultaneous transmissions versus switched full-duplex Ethernet.

## A2 — Network model, topology and standards (5 marks)

### A2.1 Topologies (2)
Compare bus, star, ring, mesh and tree. Explain single cable/device failure effects, collision/contention, fault isolation, scalability, cabling complexity, performance and cost. Recommend switched star inside a laboratory and a hierarchical tree with redundant fibre paths between campus buildings.

### A2.2 OSI communication (2)
Trace a document sent from a laptop to a printer in another building through all seven OSI layers:
- Application: print service/application data.
- Presentation: data representation, formatting, encryption/compression where applicable.
- Session: dialogue/session management where applicable.
- Transport: TCP/UDP, process ports, segmentation, reliability/flow control.
- Network: IPv4/IPv6 addressing and routing; packet.
- Data Link: Ethernet/Wi-Fi framing and MAC addressing; frame.
- Physical: electrical/optical/radio signalling; bits.
Explain encapsulation and decapsulation. Ethernet framing is Layer 2; physical signalling is Layer 1. Note that practical protocol stacks do not always implement OSI layers as separate software modules.

### A2.3 Protocols, standards and reference models (1)
Differentiate protocol and standard. Explain ISO, IEEE and IETF roles. Compare the seven-layer OSI model with the common four-layer TCP/IP model and map their layers. Explain vendor interoperability. Alternative analysis: explain how troubleshooting changes when using TCP/IP as the only model; give one physical-link, one network-layer and one application-layer fault and show how layered diagnosis narrows the fault.

## A3 — Transmission media, Ethernet and 5G (5 marks)

### A3.1 Medium selection (2)
Compare UTP twisted pair, coaxial, optical fibre and wireless by distance, bandwidth, attenuation, EMI, security, installation and maintenance cost. Recommend:
- 70-m laboratory run: compliant Cat 6 UTP within the standard channel limit.
- 500-m building backbone: suitable optical fibre and compatible Ethernet optics.
- Temporary outdoor event: managed Wi-Fi or engineered point-to-point wireless bridge, subject to capacity, interference and line-of-sight planning.
Explain why coaxial is not normally the modern switched campus-LAN access medium.

### A3.2 Ethernet frame and interface (2)
Explain MAC address, preamble/start-frame delimiter, destination/source MAC, EtherType/length, payload and frame check sequence (FCS). A 1,500-byte payload over 1 Gbps, ignoring all overhead:
- 1,500 × 8 = 12,000 bits.
- 12,000 / 1,000,000,000 = 0.000012 s = 12 microseconds.
Explain why real file-transfer rate is lower than nominal line rate: framing, inter-frame gap, protocol headers/ACKs, retransmissions, host CPU/storage, congestion and negotiation. Explain full-duplex.

### A3.3 5G (1)
Explain eMBB, URLLC and mMTC. Evaluate at least two campus applications, such as mobile learning, monitoring/IoT, temporary-event coverage or private-network mobility. Discuss spectrum, coverage, device compatibility, deployment/management cost and why advertised peak rates are not guaranteed user throughput. Alternative: compare fibre with 5G for a 500-m building link using capacity, latency, interference, mobility, deployment time, recurring cost and resilience. Recommend fibre as primary backbone and 5G as complementary/backup where justified.

## A4 — Reliable campus network (4 marks)

### A4.1 Logical and physical layout (2)
Design for administration, engineering, library, digital-learning centre, two hostels and data centre. Show endpoints, access switches, distribution/core devices, edge router/firewall, servers and wireless APs. Use copper Ethernet within buildings, fibre between buildings, managed Wi-Fi for mobile devices, hierarchical switching, VLANs, routing, redundancy, monitoring and central management. Include a labelled logical diagram.

### A4.2 Addressing and interface settings (2)
Given:
- Laboratory PC: 192.168.10.25/24
- Default gateway: 192.168.10.1
- DNS server: 192.168.10.10
- Printer: 192.168.20.50/24

The PC and printer are in different /24 subnets. Explain subnet mask, gateway and DNS. Explain why gateway 192.168.20.1 is misconfigured for PC 192.168.10.25/24 unless a special on-link/routing design exists; normally the gateway must be reachable on the PC's local subnet.

Complete and include this Python program:
~~~python
import ipaddress

def same_subnet(ip1, prefix1, ip2, prefix2):
    net1 = ipaddress.ip_network(f"{ip1}/{prefix1}", strict=False)
    net2 = ipaddress.ip_network(f"{ip2}/{prefix2}", strict=False)
    return net1 == net2

tests = [
    ("192.168.10.25", 24, "192.168.10.50", 24),
    ("192.168.10.25", 24, "192.168.20.50", 24),
    ("10.1.4.8", 16, "10.1.9.2", 16)
]
for a, p, b, q in tests:
    print(f"{a}/{p} and {b}/{q} -> {same_subnet(a,p,b,q)}")
~~~
Expected output: True, False, True in that order. Change the second address in the first test to 192.168.11.50 and record False. Explain why subnet arithmetic is safer than comparing the first three octets.
Alternative: compare static addressing and DHCP for 600 computers. Recommend DHCP for general clients, reservations for managed printers/APs where appropriate, and managed static/reserved addresses for infrastructure, servers and gateways. Discuss configuration effort, conflicts, availability and troubleshooting.

## A5 — Evaluate campus communication design (4 marks)

### A5.1 Backbone alternatives (2)
Compare 1-Gbps copper and 10-Gbps fibre over 500 m. Do not assume 1000BASE-T supports 500 m; standard twisted-pair Ethernet channel reach is generally 100 m. Compare distance, capacity, EMI, electrical isolation, upgrade potential, installation and maintenance cost. Verify exact Ethernet PHY, fibre type, optics, wavelength, reach, optical budget, connectors, switch ports and route diversity before procurement. Recommend suitable fibre for the 500-m primary backbone.
Alternative: assess a 500-m wireless bridge; require line-of-sight/Fresnel clearance, channel utilisation, interference, signal strength, throughput, weather margin and resilience. Explain when it may be backup rather than primary backbone.

### A5.2 Final recommendation (2)
State topology, backbone/access media, switching, Wi-Fi arrangement and 5G role. Rank the first three improvements for evening slowdown, Wi-Fi instability and inter-building loss, linking each to calculations or genuine evidence. Never claim measurements were observed unless outputs are provided.

# PART B — IMPLEMENTATION AND EXPERIMENTAL INVESTIGATION (25 marks)

Part B requires reproducible commands, outputs, configurations and/or screenshots. Provide procedures and evidence tables. Mark actual evidence as pending if it has not been supplied.

## B1 — Inspect and measure a real network (7 marks)

### B1.1 Interfaces (2)
On Windows use ipconfig /all, PowerShell Get-NetAdapter and Get-NetIPConfiguration. Record IPv4, mask/prefix, gateway, DNS, MAC, wired/wireless type, speed, duplex and state where available. Explain only the configuration shown by actual output.

### B1.2 Delay and path (2)
Select a local gateway, a destination in another Indian city and one outside India. Run at least 30 pings and tracert to each at two times of day. Record minimum/average/maximum RTT, loss and hops. Explain that RTT includes propagation, transmission, processing and queuing in both directions; traceroute hops may be filtered or rate-limited.

### B1.3 Throughput (2)
If an approved second endpoint exists, run iperf3 -s on the server, then:
~~~powershell
iperf3 -c <SERVER_IP> -t 20
iperf3 -c <SERVER_IP> -t 20 -P 4
iperf3 -c <SERVER_IP> -u -b 20M -t 20
~~~
Record TCP single-stream/four-stream throughput and UDP jitter/loss. Repeat wired and Wi-Fi if available. If no second endpoint exists, state the limitation; do not call an internet speed test an iperf3 LAN test.

### B1.4 Compare with targets (1)
Provide a table comparing observed interface rate, RTT, loss and throughput with the needs of a selected application.

Complete this Python program:
~~~python
RTT_MS = [4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4]

def summarise(samples):
    received = [sample for sample in samples if sample is not None]
    loss_percent = (len(samples) - len(received)) / len(samples) * 100
    average_rtt = sum(received) / len(received) if received else 0.0
    return loss_percent, average_rtt

loss, avg = summarise(RTT_MS)
print(f"packet loss {loss:.1f} %")
print(f"average RTT {avg:.2f} ms")
~~~
Expected sample output: packet loss 20.0 %, average RTT 5.00 ms. Replacing one None with 5.0 changes loss to 10.0%; average RTT uses successful replies only. These inputs are sample data, not actual measurements.
Alternative: compare active ping/iperf3 testing with passive interface counters and packet capture, including what each measures and test-load effects.

## B2 — Packet Tracer topologies and media (5 marks)

Give reproducible steps to build (1) a star laboratory LAN with switch, PCs, printer/server and gateway, and (2) a multi-building hierarchical tree with access/distribution/core, router or Layer-3 gateway, representative servers, VLANs/subnets and fibre-like backbone links. Configure addresses/default gateways; test ping and simulation-mode PDUs. Compare endpoint-cable failure with central-device/uplink failure. Compare copper access and fibre backbone. Include device count, addressing, expected/observed result and screenshot-filename tables. Explain simulator limitations: it does not measure real optical budget, cable certification, EMI or radio propagation. Do not claim a native .pkt exists unless supplied.
Alternative: repeat a topology experiment with another topology/medium and compare configuration effort, fault visibility, scalability and realism.

## B3 — Media and Ethernet performance (8 marks)

### B3.1 Wired versus Wi-Fi (2)
Provide a repeatable RTT and iperf3 plan for Ethernet and Wi-Fi. Record Wi-Fi band, signal strength, AP distance, obstacles and user load at near/far positions. Explain attenuation, interference, contention and retransmissions. Actual values require measurements.

### B3.2 Link negotiation (2)
Record negotiated speed, duplex and link state from OS/switch. In an approved isolated lab compare 100 Mbps and 1 Gbps or use a simulator. Explain speed mismatch, half/full-duplex mismatch and faulty cable/connector. Never change a production network.

### B3.3 Delay/loss (2)
Use only an isolated simulator or approved lab to test at least six combinations based on 20, 80 and 150 ms delay and 0%, 1% and 3% loss. State whether delay is one-way or round-trip. Record RTT/loss/TCP throughput; explain interactive and bulk-transfer effects. Never inject impairment into a live network.

### B3.4 Media selection (2)
Compare UTP, fibre and Wi-Fi for dense lab, building backbone and temporary event using at least four criteria. Recommend each. Label values measured, simulated or researched and state assumptions/source. Compare conventional Wi-Fi with private 5G by spectrum, coverage, mobility, compatibility, latency, capacity, cost and management.

## B4 — Final engineering decision (5 marks)

### B4.1 Expansion (2)
For 60 systems, 70% active and 3 Mbps each:
- Active = 60 × 0.70 = 42.
- Offered load = 42 × 3 = 126 Mbps.
- Minimum capacity at 70% utilisation = 126 / 0.70 = 180 Mbps.
- Recommend a practical 1-Gbps uplink, while checking aggregate demand and oversubscription.
Compare with A1.3: 84 Mbps offered and 120 Mbps minimum for 40 systems.

### B4.2 Validation (1)
Provide a validation matrix for end-to-end connectivity, correct addressing/default gateway and one selected link/device failure. Include method, expected result, observed result and limitation. Mark pending until actual Packet Tracer/real test evidence is supplied.

### B4.3 Final architecture (2)
Conclude with hierarchical access/distribution/core, fibre between buildings, Cat 6/6A endpoint copper within channel limits, managed Wi-Fi placement, full-duplex auto-negotiated Ethernet, appropriate 1-Gbps access and higher-capacity fibre backbone where demand supports it, and optional 5G as complement/backup/private mobility. Rank improvements, include approximate cost categories rather than invented vendor quotations, and discuss expansion.
Alternative: assess wireless bridges for one year versus fibre. Monitor availability, SNR, channel use, throughput, RTT, jitter, loss, weather margin and security. State that service thresholds must be agreed with the network team; identify migration triggers.

# Required report structure

1. Cover page with course, assignment, student and repository details.
2. Table of contents.
3. Assignment overview and case-study requirements.
4. Part A: A1.1–A1.3, A2.1–A2.3, A3.1–A3.3, A4.1–A4.2 and code, A5.1–A5.2; include every alternative analysis.
5. Part B: B1.1–B1.4 and code, B2, B3.1–B3.4, B4.1–B4.3; include procedures, evidence tables and every alternative analysis.
6. Consolidated calculation sheet.
7. Final engineering recommendation and conclusion.
8. Evidence index listing files/screenshots/captures actually supplied and outstanding evidence.
9. IEEE-style references.
10. Appendices containing complete Python programs, command templates, addressing plan and test tables.

# Required tables and diagrams

Include device classification; PAN/LAN/MAN/WAN; wired/wireless choices; capacity calculations; topology/failure comparison; OSI/TCP-IP mapping; media selection; Ethernet frame fields; 5G capabilities/use cases; campus logical/physical diagram; IP addressing; copper/fibre comparison; B1 interface/RTT/path/throughput evidence; B2 device/address/test/failure evidence; B3 wired/Wi-Fi, negotiation and delay/loss tables; B4 validation and prioritised recommendations.

# Final quality checks

- Verify every task number, subtask and mark against this prompt.
- Recalculate all numerical answers and show units.
- Check both Python programs and expected outputs.
- Keep 40-PC and 60-PC calculations consistent.
- Never recommend ordinary 1000BASE-T copper for a 500-m single channel.
- Preserve code indentation and fit all tables within page margins.
- Clearly distinguish actual, sample, simulated, researched and pending evidence.
- Include every Alternative Concept Analysis.
- Generate the editable Word document and, if possible, a PDF export.
- Provide both output files and a concise list of evidence still requiring collection.

## PROMPT END
