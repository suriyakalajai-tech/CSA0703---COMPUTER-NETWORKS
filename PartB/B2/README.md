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
