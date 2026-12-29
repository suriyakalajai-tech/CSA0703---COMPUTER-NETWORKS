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
