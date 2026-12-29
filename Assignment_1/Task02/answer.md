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
