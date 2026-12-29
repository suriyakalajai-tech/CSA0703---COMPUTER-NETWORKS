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
