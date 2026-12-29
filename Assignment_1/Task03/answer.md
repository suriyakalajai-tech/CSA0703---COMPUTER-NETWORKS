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
