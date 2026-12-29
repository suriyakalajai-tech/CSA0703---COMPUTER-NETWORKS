# COMPUTER NETWORKS — ASSIGNMENT 1 (CO1)

**Course:** CSA0703 — Computer Networks  
**Topic:** Physical Layer & Communication Basics  
**Student:** J. RAKSAKANTH  
**Institution:** Saveetha Institute of Medical and Technical Sciences (SIMATS)  
**Programme:** B.Tech — Computer Science and Engineering  
**Register Number:** [Fill in]  
**Submission Date:** [Fill in]  
**GitHub:** https://github.com/suriyakalajai-tech/CSA0703---COMPUTER-NETWORKS  
**Total:** 50 marks (Part A: 25; Part B: 25)

> **Evidence integrity:** Written design answers, calculations, code and procedures are consolidated below. Actual Windows network measurements, Packet Tracer project files/screenshots and controlled lab results must be supplied from a real device or approved lab. No live measurements or simulation outcomes are invented in this report. Complete all fields marked as requiring student evidence before representing the practical work as performed.

---

## PART A — DESIGN (25 MARKS)



---

<!-- Source section: Task01/answer.md -->

# Task A1 — Understand the Network and Its Communication Requirements

## A1.1 Network components (3 marks)

### End devices and intermediary devices

| Category | Devices in this campus | Function |
|---|---|---|
| End devices | Desktop PCs, laptops, printers, servers, laboratory systems, IoT sensors and monitoring endpoints | Originate or receive user/application data |
| Intermediary devices | Ethernet switches, routers, Layer-3 switches and wireless access points | Forward frames/packets and connect network segments |

A **network interface card (NIC)** connects an end device to Ethernet or Wi-Fi. It implements the link interface, has a link-layer MAC address and converts data from the host network stack into signals for the transmission medium. A **transmission link** carries electrical signals over copper, light over fibre, or radio waves over a wireless channel.

**Network software** includes the operating-system TCP/IP stack, NIC drivers, protocol implementations, DHCP/DNS clients, network-management tools and client/server applications.

### File-access sequence

1. The student's file-client application resolves the server name using DNS if a name is used.
2. The host checks the destination IP against its subnet. If remote, it sends the packet to its configured default gateway.
3. The OS transport and IP layers prepare TCP/UDP and IP information; Ethernet or Wi-Fi adds link-layer framing.
4. The NIC transmits the frame. An access switch forwards it using its MAC address table.
5. If the server is in another subnet/building, the Layer-3 gateway routes the IP packet towards the data-centre network. Each routed hop uses a new local link-layer frame.
6. The server NIC and protocol stack receive and decapsulate the data. The server application checks the request and returns the file data through the reverse process.

### Recommended laboratory-to-backbone equipment

Use managed access switches with sufficient 1-Gbps (or higher where justified) full-duplex access ports, Cat 6/6A copper runs to fixed PCs within the standards-compliant channel limit, and fibre uplinks from access to the building distribution switch. The distribution/core layer should provide Layer-3 routing, VLAN gateways, ACLs and redundant fibre uplinks. Wireless access points connect to PoE-capable managed switches. Servers connect to a data-centre switch. Use UPS-backed network equipment and central monitoring.

## A1.2 Network classification and connections (2 marks)

| Category | Coverage | Campus relevance |
|---|---|---|
| PAN | A person's immediate devices | Bluetooth link between a student's phone and headset |
| LAN | Room, building or campus local network | The university-owned campus network |
| MAN | Metropolitan/city-scale network | A provider or university network interconnecting distant city sites |
| WAN | Large geographic/regional/national/international network | Internet and remote-campus connectivity |

The campus infrastructure is primarily a **campus LAN** because it connects university buildings under coordinated administration. Internet access or a provider-operated metropolitan connection may extend it through a MAN/WAN.

A **point-to-point** connection joins two endpoints, such as a dedicated fibre uplink between two switches. A **multipoint** link is shared by multiple stations, such as a Wi-Fi channel or legacy shared Ethernet segment.

| Location | Recommended access | Reason |
|---|---|---|
| Laboratories | Switched wired Ethernet for desktops; Wi-Fi for personal/mobile devices | Stable capacity, low variation and easier troubleshooting for fixed high-use systems |
| Library | Managed high-density Wi-Fi plus wired ports for fixed PCs/printers | Supports mobility; AP placement and channel planning are important under high user density |
| Hostels | Managed Wi-Fi for mobile users, with wired backhaul and optional room Ethernet | Mobility and practical coverage; wired backhaul avoids relying on wireless mesh for all traffic |
| Data centre/admin | Wired Ethernet and fibre uplinks | Predictable performance, security controls and capacity |

## A1.3 Link-capacity calculation (2 marks)

Given: 40 computers, 70% simultaneous activity, 3 Mbps average offered traffic per active computer.

- Active computers = 40 × 0.70 = **28**
- Aggregate offered traffic = 28 × 3 Mbps = **84 Mbps**
- At a maximum target utilisation of 70%, a 100-Mbps link carries 100 × 0.70 = **70 Mbps** at the target. Since 84 Mbps > 70 Mbps, the 100-Mbps uplink is **inadequate**.
- Minimum nominal link capacity = 84 / 0.70 = **120 Mbps**.
- Practical recommendation: **1-Gbps full-duplex Ethernet** as the next common standard capacity, subject to checking aggregate traffic from other labs and oversubscription.

### Alternative: shared 100-Mbps hub segment

If 28 active computers share 100 Mbps equally, the idealised average is 100 / 28 = **3.57 Mbps per active computer** before protocol overhead and contention. A hub repeats traffic to all ports, so stations share one collision domain and simultaneous transmissions contend; collisions/backoff reduce useful throughput. A switched full-duplex access port gives each connected endpoint its own link capacity and separate collision domain. The switch uplink can still become oversubscribed, so its capacity must be engineered for aggregate demand.



---

<!-- Source section: Task02/answer.md -->

# Task A2 — Network Model, Topology and Standards

## A2.1 Topology comparison (2 marks)

| Topology | Operation | Single-failure effect | Campus evaluation |
|---|---|---|---|
| Bus | Nodes share one backbone cable | Backbone break can disconnect the segment; contention grows with load | Low cabling cost but poor scalability and fault isolation; not recommended for a modern campus LAN |
| Star | Each endpoint has a dedicated link to a central switch | Endpoint cable failure affects one endpoint; central switch failure affects its attached devices | Excellent lab access design; simple expansion and fault isolation, but central switch needs protection |
| Ring | Each node connects to two neighbours in a closed loop | A basic unprotected ring break can interrupt communication | Can be resilient with protection protocols, but adds operational complexity |
| Mesh | Nodes have multiple interconnections | Alternate paths may survive a link failure | High resilience, but expensive and complex at full scale |
| Tree/hierarchical | Access, distribution and core layers form branches | Failure of an unprotected aggregation/uplink can isolate a branch | Scalable campus design; use redundant uplinks and resilient core paths |

**Recommendation:** Use a switched star within each laboratory, with access switches connecting PCs and printers. Use a hierarchical tree across campus buildings: building access switches connect to distribution switches, which connect over redundant fibre paths to a resilient core/data-centre layer. This balances cost, scalability, fault isolation and performance.

## A2.2 OSI communication: laptop to printer in another building (2 marks)

| OSI layer | Function in this task | Example / PDU |
|---|---|---|
| 7 Application | User print service and job submission | IPP, SMB or application print service; data |
| 6 Presentation | Represents/encodes data and may encrypt or format it | Character/data representation, TLS-related presentation functions in a conceptual mapping; data |
| 5 Session | Establishes and manages a logical dialogue where applicable | Session management; data |
| 4 Transport | End-to-end process delivery, segmentation, reliability/flow control where TCP is used | TCP or UDP; segment/datagram |
| 3 Network | Logical addressing and routing between subnets/buildings | IPv4/IPv6; packet |
| 2 Data Link | Local-link framing and MAC addressing; switch forwarding | Ethernet (IEEE 802.3) or Wi-Fi (802.11); frame |
| 1 Physical | Transmits bits as electrical, optical or radio signals | Copper, fibre, radio; bits |

**Encapsulation:** At the sender, each lower layer adds control information around the data from the layer above. The frame is transmitted over the local medium. Routers remove the incoming link-layer frame and create a new frame for the next link while forwarding the IP packet. At the destination, **decapsulation** removes the headers/trailers as data moves up the stack to the print service. Ethernet framing is Layer 2; physical signalling is Layer 1. Modern implementations combine functions and do not always implement the OSI layers as seven separate software modules.

## A2.3 Protocols, standards and reference models (1 mark)

A **protocol** defines rules, message formats and procedures used by communicating systems. A **standard** is an agreed specification that supports consistent implementation and interoperability.

- **ISO:** develops international standards and published the OSI reference model.
- **IEEE:** develops LAN/MAN standards, including IEEE 802.3 Ethernet and IEEE 802.11 wireless LAN.
- **IETF:** publishes Internet standards and RFCs, including IP, TCP and related protocols.

| OSI model | Common TCP/IP model |
|---|---|
| Application + Presentation + Session | Application |
| Transport | Transport |
| Network | Internet |
| Data Link + Physical | Link / Network Access |

The OSI model has seven layers; the commonly used TCP/IP teaching model has four. Both provide a way to organise communication functions. Vendor-neutral standards let switches, routers, computers and APs from different manufacturers exchange frames and packets using compatible protocols.

### Alternative: TCP/IP-only troubleshooting

TCP/IP grouping can be simpler for protocol configuration, but the seven-layer OSI model gives finer diagnostic labels. Examples: (1) Physical — damaged cable or no radio association; (2) Network — wrong IP address, mask or route; (3) Application — DNS service or print application unavailable. A layered approach checks lower-layer connectivity before assuming an application fault. A practical sequence is link state → local IP configuration → gateway/reachability → name resolution → application service.



---

<!-- Source section: Task03/answer.md -->

# Task A3 — Transmission Media, Ethernet and 5G

## A3.1 Medium selection (2 marks)

| Medium | Distance/capacity | Interference and attenuation | Cost/security/maintenance |
|---|---|---|---|
| UTP twisted pair | Cost-effective Ethernet access; standard copper Ethernet channel generally limited to 100 m | Susceptible to EMI depending on environment and cable construction; signal loss increases with length | Low installation cost, easy termination; physical access and cable security matter |
| Coaxial | Used in RF, broadband and legacy/specialised systems | Shielding helps reject external interference; attenuation depends on frequency and cable | More specialised connectors and less common for modern switched campus access |
| Optical fibre | Supports hundreds of metres to kilometres and high-capacity links depending on fibre/optics | Immune to electromagnetic interference; optical loss and connector/splice quality must be budgeted | Higher initial optics/installation cost, electrical isolation, strong backbone capacity and upgrade options |
| Wireless | Flexible, fast to deploy, mobility | Shared spectrum; attenuation from distance/obstacles and interference/contending users | Lower cabling effort but requires AP/bridge planning, security configuration and ongoing radio management |

**Recommendations:**
1. **70-m laboratory run:** Cat 6 UTP Ethernet is suitable within the standard 100-m channel limit, assuming compliant cable and installation.
2. **500-m data-centre-to-building link:** optical fibre with compatible switches/transceivers; select multimode or single-mode based on the chosen Ethernet PHY, reach and optical budget.
3. **Temporary outdoor event:** managed Wi-Fi, or a properly engineered point-to-point wireless bridge if the event needs a dedicated backhaul and line of sight is available. Capacity must be planned for user density.

Coaxial may be appropriate for RF/legacy systems, but it is not the normal modern campus switched-LAN access medium.

## A3.2 Ethernet frame and interface configuration (2 marks)

A MAC address identifies a Layer-2 interface on a local link. A basic Ethernet frame contains destination MAC, source MAC, EtherType/length, payload and frame check sequence (FCS). The preamble and start-frame delimiter support receiver synchronisation and frame-start recognition. The EtherType identifies the encapsulated upper-layer protocol (for example IPv4 or IPv6); the FCS detects frame corruption.

Given payload = 1,500 bytes and link rate = 1 Gbps:

- Bits = 1,500 × 8 = 12,000 bits
- Time = 12,000 bits / 1,000,000,000 bits/s
- Time = 0.000012 s = **12 microseconds (12 μs)**

This is the ideal payload-only transmission time. Actual file-transfer throughput is lower because Ethernet adds headers, FCS, preamble and inter-frame gap; IP/TCP/UDP add headers; TCP acknowledgements, congestion control and retransmissions consume capacity; and host CPU, storage, drivers and application behaviour can limit throughput. The configured link rate is not the same as measured application goodput.

Full duplex permits simultaneous transmission and reception. Auto-negotiation allows both ends to select a common supported speed and duplex mode. Both ends should have compatible settings; a mismatch can cause errors and poor performance.

## A3.3 5G networks (1 mark)

5G service categories include:
- **eMBB:** enhanced Mobile Broadband for high data rates.
- **URLLC:** Ultra-Reliable Low-Latency Communications for demanding low-delay/high-reliability applications.
- **mMTC:** massive Machine-Type Communications for large numbers of connected devices.

Possible campus uses include high-capacity student connectivity for immersive/AR learning and connected sensors or mobile robots for monitoring. 5G uses cellular radio access and a mobile core with managed mobility and licensed/shared spectrum arrangements. Wi-Fi is a local wireless LAN administered through campus APs and WLAN controllers. 5G does not replace Ethernet or IP/transport/application protocols: it is an access technology that carries IP-based services.

**Fibre versus 5G for a 500-m building link:** Fibre is the preferred primary backbone because it offers predictable capacity, low and stable latency, EMI immunity and no radio-spectrum contention. A 5G link can be deployed without trenching and can provide mobility or a diverse backup path, but its throughput/latency depend on spectrum, coverage, radio conditions, load and service terms; recurring service and compatible equipment may add cost. Use 5G as complementary connectivity rather than the default replacement for a campus fibre backbone.



---

<!-- Source section: Task04/answer.md -->

# Task A4 — Reliable Campus Network

## A4.1 Logical and physical layout (2 marks)

The campus case study contains an administration block, engineering block, library, digital-learning centre and two hostels, with a data centre. The design uses a hierarchical switched architecture.

```mermaid
flowchart TB
  ISP((Internet / WAN))
  EDGE[Edge Router / Firewall]
  CORE1[Core L3 Switch A]
  CORE2[Core L3 Switch B]
  DC[Data-centre Switches and Servers]
  ISP --> EDGE
  EDGE --> CORE1
  EDGE --> CORE2
  CORE1 <-->|Redundant fibre| CORE2
  CORE1 <-->|Fibre| ADMIN[Administration Distribution]
  CORE2 <-->|Fibre| ENG[Engineering Distribution]
  CORE1 <-->|Fibre| LIB[Library Distribution]
  CORE2 <-->|Fibre| DLC[Digital-learning Distribution]
  CORE1 <-->|Fibre| HOSTEL[Hostel Distribution]
  CORE2 <-->|Fibre| DC
  ADMIN --> ASW1[Access Switches]
  ENG --> ASW2[Access Switches]
  LIB --> ASW3[Access Switches + PoE APs]
  DLC --> ASW4[Access Switches + PoE APs]
  HOSTEL --> ASW5[Access Switches + PoE APs]
  ASW1 --> A[PCs / Printers]
  ASW2 --> B[Lab PCs / Lab Systems]
  ASW3 --> C[Library PCs / Wi-Fi]
  ASW4 --> D[Learning Systems / Wi-Fi]
  ASW5 --> E[Hostel Users / Wi-Fi]
  DC --> F[File / DNS / DHCP / Application Servers]
```

**Physical media and roles**
- **Access:** managed switches connect fixed PCs, printers, laboratory devices and APs. Use Cat 6/6A UTP for compliant in-building endpoint channels.
- **Distribution:** aggregate access switches and provide VLAN routing/policy for each building.
- **Core:** redundant Layer-3 switches provide high-capacity inter-building routing. Use fibre between buildings; use physically diverse routes where feasible.
- **Edge:** router/firewall connects the campus to the ISP/WAN and enforces security policy.
- **Data centre:** redundant switches connect file, DNS, DHCP, authentication and application servers.
- **Wireless:** centrally managed, PoE-powered APs provide coverage in library, learning centre and hostels. Survey coverage/capacity and plan channels; avoid relying on one AP for a crowded floor.

Use VLANs to separate administration, students, laboratories, servers, printers and management. Apply ACLs between VLANs, central monitoring, configuration backups, UPS protection and redundant uplinks/core paths. This supports growth, fault isolation and centralised management.

## A4.2 Addressing and interface settings (2 marks)

- PC: **192.168.10.25/24** → network **192.168.10.0/24**.
- Printer: **192.168.20.50/24** → network **192.168.20.0/24**.
- They are in **different subnets**. They communicate through a router or Layer-3 switch with routes/gateways for both subnets and suitable ACLs.
- Subnet mask **255.255.255.0 (/24)** identifies the network and host portions of the IPv4 address.
- Default gateway **192.168.10.1** forwards traffic destined for remote subnets.
- DNS server **192.168.10.10** resolves host names to IP addresses.
- Gateway **192.168.20.1** is incorrect for the stated PC configuration because it is outside the PC's local 192.168.10.0/24 subnet. The PC normally cannot reach that gateway directly without an unusual on-link route; configure the local VLAN gateway, expected here to be 192.168.10.1.

### Static addressing versus DHCP

Use DHCP for the 600 user computers and most mobile endpoints to reduce manual work and address conflicts. Use DHCP reservations for devices that need predictable addresses but centralised management. Use static or carefully reserved addresses for routers, Layer-3 interfaces, switches' management interfaces, servers and infrastructure services. Printers can use reservations or documented static addresses. Provide redundant DHCP service/relay and monitor scope utilisation.

### Python solution

See `../scripts/subnet_check.py`. It uses Python's `ipaddress.ip_network(..., strict=False)` and compares network objects, not text prefixes. Expected outputs are True, False, True; changing the first test's second address to 192.168.11.50 returns False.



---

<!-- Source section: Task05/answer.md -->

# Task A5 — Evaluate the Campus Communication Design

## A5.1 Backbone alternatives (2 marks)

Both routes are 500 m. A standard 1000BASE-T twisted-pair copper channel is limited to 100 m over compliant cabling; therefore a single 500-m UTP run cannot be treated as a standards-compliant 1-Gbps Ethernet channel. A copper design would need suitable intermediate active equipment and power/maintenance at each point, or a different supported physical-layer technology.

| Criterion | 1-Gbps copper proposal | 10-Gbps optical-fibre proposal |
|---|---|---|
| 500-m reach | Ordinary twisted-pair 1000BASE-T channel does not support this reach | Supported by suitable fibre type and Ethernet optical transceivers selected for 500 m |
| Capacity | 1 Gbps nominal if a supported copper PHY/channel is used | 10 Gbps nominal |
| EMI | Copper can be affected by electromagnetic noise | Fibre is immune to EMI |
| Electrical isolation | Conductive path may create grounding/surge concerns between buildings | Dielectric fibre provides electrical isolation |
| Upgrade potential | Limited by copper PHY and intermediate equipment | Higher-capacity optics/ports may allow backbone upgrades |
| Cost/maintenance | Cable may be inexpensive, but 500-m reach requires additional active equipment and power | Higher initial fibre/optics/civil-work cost; good long-term backbone capability |
| Reliability | Depends on cable path, intermediate devices and electrical environment | Depends on fibre route, connectors, splices, optical budget and protection |

**Recommendation:** Select fibre for the 500-m primary backbone. Before procurement verify the exact IEEE Ethernet PHY, single-mode/multimode fibre type, wavelength, optical reach and budget, connector type, transceiver compatibility, switch port capability, route diversity, installation certification and vendor support. Do not assume all 10-Gbps optics work with every fibre type or distance.

## A5.2 Final recommendation and priority (2 marks)

Use a hierarchical tree campus network with switched star access inside each building, redundant Layer-3 core/distribution paths and fibre inter-building backbone. Use Cat 6/6A copper to fixed devices within the 100-m channel limit; use managed Wi-Fi for mobile devices; configure full-duplex auto-negotiated Ethernet with compatible settings at both ends. Use 1-Gbps access/uplinks where demand supports it and 10-Gbps or higher fibre backbone where measured aggregate traffic and growth justify it. Use 5G as complementary mobility/private-network/backup connectivity, not as a universal Ethernet/fibre replacement.

**Priority order**
1. **Resolve inter-building communication loss:** inspect fibre/copper path, optics, interface counters, errors, power and routing; replace non-compliant 500-m copper backbone with certified fibre and provide path redundancy.
2. **Fix crowded-area Wi-Fi instability:** conduct an AP/site survey; review channel utilisation, interference, AP placement, client density, roaming and wired backhaul; add or reposition managed APs based on measured capacity.
3. **Address evening file-transfer slowdown:** collect switch uplink utilisation, interface errors/discards, server/storage load and iperf3 results; upgrade oversubscribed uplinks or server links only where measurements identify a bottleneck.

**Wireless bridge alternative:** A 500-m point-to-point bridge may be a temporary backup if line of sight and Fresnel clearance are adequate and testing confirms throughput, latency, jitter, packet loss, signal-to-noise ratio, channel utilisation, weather/fade margin, security and redundancy. Monitor service-level thresholds agreed by the university (for example, minimum sustained throughput, maximum RTT/loss and availability). Migrate to fibre if the bridge fails the agreed thresholds, experiences interference/weather-related outages, lacks sufficient growth capacity, or cannot provide a diverse reliable path. Fibre remains the preferred primary backbone.

**Cost and expansion:** Fibre has higher initial civil-work/optics costs, but avoids powered intermediate repeaters over this campus distance and supports capacity growth. Stage upgrades by the measured bottleneck, retain spare fibre strands/duct capacity, use modular switches and reserve port/power capacity for additional labs and APs.



---

## PART B — IMPLEMENTATION & EXPERIMENTAL INVESTIGATION (25 MARKS)



---

<!-- Source section: PartB/B1/README.md -->

# Task B1 — Inspect and Measure a Real Network (7 marks)

**Do not paste invented outputs.** This task requires the student's own Windows 11 interface and internet connection. The included PowerShell script in `evidence/commands/collect_windows_evidence.ps1` saves raw command output to a timestamped folder.

## B1.1 Interface inspection
Run PowerShell as a normal user and execute the script. It collects `ipconfig /all`, `Get-NetAdapter`, `Get-NetIPConfiguration` and DNS configuration. Record adapter name, wired/Wi-Fi type, IPv4, subnet mask, gateway, DNS, MAC, link speed and status. Redact public IPs, usernames, Wi-Fi SSIDs and any private information before making the repository public.

## B1.2 Delay and path
Choose three reachable targets: a local gateway, a host in another Indian city and a host outside India. At two different times, run at least 30 pings per target and `tracert`. The script provides a command template; run each test at both times and preserve raw output. Record min/average/max RTT and packet loss. RTT includes propagation, transmission, processing and queuing in both directions. Traceroute hops may not respond because of ICMP filtering/rate limiting; a hop's displayed RTT is cumulative to that hop, not the delay added by that router alone.

## B1.3 Throughput
If an approved second computer/test server is available, start `iperf3 -s` on it. From the test PC run:
```powershell
iperf3 -c <SERVER_IP> -t 20
iperf3 -c <SERVER_IP> -t 20 -P 4
iperf3 -c <SERVER_IP> -u -b 20M -t 20
```
Use only an endpoint you own or have permission to test. Record link type, negotiated rate, duration, TCP throughput, UDP jitter and loss. Repeat over Ethernet and Wi-Fi if both are available. If no second endpoint exists, record the limitation; do not claim a public speed-test result is an iperf3 LAN test.

## B1.4 Compare with design targets
Use `scripts/ping_summary.py` for the supplied assignment example. For actual results, compare observed link speed, RTT, loss and throughput with the needs of file transfer, browsing or voice/video. The code example's 20.0% loss and 5.00-ms average are **provided sample data**, not the student's measured network.

See `../../evidence/templates/network_measurements.csv`.



---

<!-- Source section: PartB/B2/README.md -->

# Task B2 — Simulate Network Topologies and Media (5 marks)

A genuine Cisco Packet Tracer `.pkt` file must be created and saved from Packet Tracer. A text description cannot substitute for the native project file; no fabricated `.pkt` file is included.

## Model 1: laboratory star
- One 2960 access switch, at least four PCs and one printer/server.
- Connect endpoints to the central switch using copper straight-through links.
- Suggested VLAN/subnet: Lab VLAN 10, 192.168.10.0/24; gateway 192.168.10.1.
- Configure host addresses in the same subnet and test host-to-host and host-to-gateway connectivity.
- Disconnect one PC's access cable: only that PC should lose connectivity.
- Restore it, then power off the central switch: all attached endpoints should lose connectivity.

## Model 2: multi-building hierarchical tree
- Two Layer-3/core switches or one core and a router, building distribution switches, and representative access switches.
- Represent administration, engineering, library, digital-learning and hostel branches.
- Use separate VLANs/subnets, for example:
  - Administration: 192.168.10.0/24
  - Engineering: 192.168.20.0/24
  - Library: 192.168.30.0/24
  - Digital learning: 192.168.40.0/24
  - Hostels: 192.168.50.0/24
  - Servers: 192.168.60.0/24
- Use Layer-3 SVIs or router interfaces as each VLAN's .1 gateway. Enable routing as supported by the chosen devices.
- Represent inter-building uplinks as fibre in the simulator where supported; endpoint access is copper. Explain that simulation does not measure real optical power budget, cable certification, EMI or radio propagation.

## Evidence to save
1. Save the actual `.pkt` project in this folder.
2. Export or capture labelled topology screenshots.
3. Record device counts, IP plan, successful ping/PDU tests.
4. Record one endpoint-cable failure and one central/uplink failure; show expected and observed results.
5. Compare star and tree in fault isolation, expansion, cabling and cost.
6. Include one alternative topology/medium comparison.

Use Packet Tracer's own supported device/port features; do not claim a simulated link is a field measurement.



---

<!-- Source section: PartB/B3/README.md -->

# Task B3 — Media and Ethernet Performance (8 marks)

This section needs measured or explicitly simulated results. Keep the provenance of every value clear.

## B3.1 Wired versus Wi-Fi
Measure ping RTT and (where an approved iperf3 endpoint is available) TCP throughput over Ethernet and Wi-Fi. For Wi-Fi record 2.4/5-GHz band if known, signal strength, approximate AP distance, obstacles and user load. Repeat near and farther from the AP. Explain attenuation, interference, shared-medium contention and retransmissions. Do not invent measurements if one medium is unavailable.

## B3.2 Ethernet negotiation
Record negotiated speed, duplex and link state from the OS or switch. In an instructor-approved isolated lab, compare a 100-Mbps and 1-Gbps link or use Packet Tracer to represent them. Never change a production network's speed/duplex settings without approval. A mismatch can produce errors and poor throughput; faulty cable pairs/connectors or excessive channel length may prevent the expected rate.

## B3.3 Delay and loss matrix
Use an isolated simulator or approved lab environment only. Do not inject delay/loss into a live campus/home network. Required examples in the assignment include delay settings of 20, 80 and 150 ms and loss settings of 0%, 1% and 3%; collect at least six combinations. State whether delay is one-way or applied in both directions. Record ping RTT/loss and TCP throughput. Increasing delay increases RTT; loss generally reduces TCP throughput through retransmissions and congestion control. Interactive traffic is sensitive to delay/jitter/loss; bulk transfer may continue more slowly.

## B3.4 Media selection
Compare UTP, fibre and Wi-Fi for a high-density lab, building backbone and temporary event space using distance, capacity, interference, reliability, mobility, cost and maintenance. 5G private network is an alternative for managed mobility but needs compatible devices, spectrum/coverage, radio planning and investment. Label every value as measured, simulated or researched.

Template: `../../evidence/templates/b3_results.csv`.



---

<!-- Source section: PartB/B4/README.md -->

# Task B4 — Final Engineering Decision (5 marks)

## B4.1 Expansion calculation (2 marks)

For 60 computers, 70% simultaneous activity and 3 Mbps per active computer:
- Active computers = 60 × 0.70 = **42**
- Offered traffic = 42 × 3 Mbps = **126 Mbps**
- Required link capacity at no more than 70% utilisation = 126 / 0.70 = **180 Mbps**
- Recommend a practical **1-Gbps uplink** as the next common Ethernet capacity, while checking other labs' aggregate demand and uplink oversubscription.

Compared with A1.3, active systems rise from 28 to 42; offered load rises from 84 to 126 Mbps; required capacity rises from 120 to 180 Mbps.

## B4.2 Validation
Record at least three tests using the actual Packet Tracer model and real measurements where available:
1. Host-to-local-gateway ping — expected success with correct VLAN/IP/mask/gateway.
2. Inter-subnet ping or server access — expected success when routing and ACLs permit it.
3. Failure/recovery — disconnect a selected redundant uplink or endpoint cable; document expected and observed scope of outage and recovery.

Also test DNS resolution if a DNS server is configured. Record command, expected result, observed result and limitation. Do not mark a test as passed unless it was actually run.

## B4.3 Final recommendation
Adopt hierarchical switched access/distribution/core, fibre between buildings, Cat 6/6A copper to endpoints within channel limits, managed Wi-Fi for mobile users and 5G only as a complementary service/backup/private-network option. Rank upgrades based on measured failure, Wi-Fi congestion and oversubscribed links. Include implementation cost categories (civil works, fibre/optics, switches, APs, licences/support, power/UPS) and expansion allowance.

For a one-year wireless-bridge interim approach, require clear line of sight/Fresnel clearance, acceptable channel utilisation, SNR, throughput, RTT/jitter/loss, weather margin, secure management and a redundant path. Define service thresholds with the network team before deployment. Migrate to fibre if availability or performance misses those thresholds, interference becomes persistent, weather causes outages or capacity growth is needed.



---

## FINAL SUBMISSION CHECKLIST

- [ ] Fill in register number and submission date.
- [ ] Verify operating-system, Python, Cisco Packet Tracer and Wireshark versions.
- [ ] Attach actual Windows interface output and raw ping/tracert results from the student's own device.
- [ ] Attach iperf3 results only if an approved second endpoint was available.
- [ ] Save the native Packet Tracer .pkt project and labelled screenshots after actually building and testing the models.
- [ ] Complete B3 measurement tables using actual approved tests or clearly labelled simulator/research values.
- [ ] Record actual validation outcomes and limitations.
- [ ] Review the report and ensure all evidence is present before submission.

**Document formatting for Word export:** Times New Roman throughout; 12-pt black justified body text; A4 pages; approximately 1-inch margins; 1.15 line spacing; black bold headings; code in Consolas; clear tables; page numbers; diagrams only where technically useful.


---

# SUPPLEMENTARY CLOUD-WORKSPACE EXECUTION RECORD (2026-12-29)

This supplement was added after attempting to execute the practical work in the available cloud workspace. It must be kept distinct from measurements on the student's own Windows 11 computer.

## B1 — Available environment inspection

The available execution host was Linux 6.18.64 x86_64 with Python 3.13.5. Its visible virtual interface was eth0, UP, with address 172.26.39.221/22; the connected subnet was 172.26.36.0/22, default gateway 172.26.36.1 and configured DNS resolver 168.63.129.16.

The ping utility could not open a raw socket (Operation not permitted). A traceroute to 1.1.1.1 displayed the virtual gateway repeatedly and did not provide a reliable end-to-end route trace. A TCP connection to 1.1.1.1:443 was refused and DNS resolution for www.google.com failed. iperf3, Wireshark/tshark and Cisco Packet Tracer were not installed. No physical Wi-Fi adapter or signal data was exposed.

**Interpretation:** This is an actual snapshot of the isolated cloud execution environment only. It is not the student's Windows 11 configuration or campus/home network. It supplies no valid end-to-end RTT, packet-loss, throughput or Wi-Fi measurement. Full details are in `evidence/cloud_workspace_observations.md`.

## B2 — Executed logical topology simulation

A Python graph-connectivity simulator was executed for a switched star and a simplified hierarchical campus tree. The test showed:
- Before failure, PC1 could reach the printer.
- Removing PC1's access cable isolated PC1 while PC2 retained connectivity to the printer.
- The campus tree initially connected the administration PC to the file server.
- Removing the single library uplink isolated the library branch while the administration branch remained connected.

This is a logical connectivity simulation, not Cisco Packet Tracer. It does not produce a native .pkt project, Ethernet frames, VLAN/CLI configuration, routing protocol behaviour or Packet Tracer screenshots. See `PartB/B2/CLOUD_LOGICAL_SIMULATION.md`.

## B3 — Executed analytical delay/loss model

A small Python model was executed using an explicitly symmetric one-way-delay assumption. It calculated assumed RTT values of 40 ms for 20-ms one-way delay, 160 ms for 80-ms one-way delay and 300 ms for 150-ms one-way delay. The listed 0%, 1% and 3% loss values are scenario inputs only.

No packets were delayed or dropped. These are analytical calculations, not measured ping results, throughput results or a real impairment experiment. See `PartB/B3/CLOUD_ANALYTICAL_MODEL.md`.

## Expanded automated testing

The repository now contains 13 automated unit tests covering subnet membership, invalid IP handling, ping-sample calculations, topology failure isolation and the analytical RTT calculation. The complete suite executed successfully: **13 tests passed**.

## Remaining authentic evidence

The following still require a real Windows 11 device, a permitted network endpoint or Cisco Packet Tracer:
- Student-device `ipconfig /all`, adapter state and negotiated link speed.
- Real ping and traceroute tests to the specified destinations at the required time windows.
- Real iperf3 TCP/UDP measurements where an approved second endpoint exists.
- Wired-versus-Wi-Fi signal and throughput measurements.
- Native Packet Tracer .pkt file and screenshots/PDUs.
- Actual controlled delay/loss experiments in an isolated network emulator or lab.

Do not describe this supplementary cloud evidence as satisfying those device-specific requirements.
