# B1 — Cloud Workspace Network Observations (Substitute Evidence)

**Collection date:** 2026-12-29  
**Environment:** Isolated Linux execution container used for this assignment work  
**Important scope:** These observations describe the assistant's temporary cloud workspace. They are NOT the student's Windows 11 laptop, campus LAN, home network, or ISP connection. They are supplementary evidence only and cannot replace a faculty requirement for measurements from the student's own device.

## Interface and route snapshot

Commands executed: `ip -brief addr`, `ip route`, `cat /etc/resolv.conf`.

| Item | Observed value |
|---|---|
| Operating environment | Linux 6.18.64 x86_64 |
| Interface | eth0, UP |
| Container IPv4 | 172.26.39.221/22 |
| Link subnet | 172.26.36.0/22 |
| Default gateway | 172.26.36.1 |
| Configured DNS resolver | 168.63.129.16 |
| Python | 3.13.5 |
| ping utility | Present |
| traceroute utility | Present |
| iperf3 | Not installed |
| Wireshark/tshark | Not installed |
| Cisco Packet Tracer | Not installed |

## Connectivity test limitations

- ICMP ping to the default gateway and public target 1.1.1.1 could not open a raw socket: `Operation not permitted`. No ping RTT or packet-loss statistic can therefore be reported.
- Traceroute to 1.1.1.1 displayed the container gateway (172.26.36.1) repeatedly in the first visible hops. This is consistent with restricted/virtualised routing behaviour and is not a trustworthy end-to-end route trace.
- TCP connection attempt to 1.1.1.1:443 was refused.
- DNS lookup for www.google.com failed with a temporary name-resolution error.
- No iperf3 endpoint, physical Ethernet/Wi-Fi adapter, radio signal measurement, or second test host was available.

**Result:** The cloud workspace has a visible virtual network interface and default route, but its restrictions prevent meaningful end-to-end ICMP, traceroute, DNS, throughput and wireless measurements. No numerical RTT, packet loss, bandwidth or Wi-Fi result is fabricated.

## Submission interpretation

Use this as a clearly labelled environment-limitation record only. If the rubric explicitly asks for Windows 11 `ipconfig /all`, adapter link speed, real ping/tracert, Wi-Fi signal, or iperf3 throughput, those requirements remain unfulfilled by this cloud-only substitute.
