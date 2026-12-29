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
