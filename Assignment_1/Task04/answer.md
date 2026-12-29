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
