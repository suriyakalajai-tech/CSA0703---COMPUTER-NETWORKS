# B2 Supplement — Executed Logical Topology Simulation

**Status:** Executed Python graph simulation; not Cisco Packet Tracer and not a native .pkt project.

The script `../../scripts/campus_topology_sim.py` constructs:
- A switched star with four PCs and a printer.
- A simplified hierarchical campus tree with administration, engineering, library, digital-learning, hostel and data-centre branches.

It tests end-to-end graph reachability before and after selected link removals.

## Executed output

```text
CAMPUS LOGICAL TOPOLOGY SIMULATION — NOT PACKET TRACER
Star: PC1 to PRINTER: True
After PC1 cable failure: PC1 to PRINTER: False
After PC1 cable failure: PC2 to PRINTER: True
Campus tree: ADMIN-PC to FILE-SERVER: True
After single library uplink failure: LIB-PC to FILE-SERVER: False
After single library uplink failure: ADMIN-PC to FILE-SERVER: True
```

## Interpretation

The endpoint cable failure isolates PC1 while leaving other star-connected endpoints operational. The single library uplink failure isolates the library branch in this simplified single-homed tree, while the administration branch remains connected. This demonstrates why the proposed campus design should use redundant distribution/core paths where availability requires them.

**Limitation:** This is a logical graph-connectivity test. It does not emulate Ethernet frames, VLAN configuration, spanning tree, routing protocols, optical links, device CLI, Packet Tracer PDUs or real cable behaviour. It must not be presented as a Packet Tracer screenshot or native simulation.
