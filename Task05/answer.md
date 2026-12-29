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
