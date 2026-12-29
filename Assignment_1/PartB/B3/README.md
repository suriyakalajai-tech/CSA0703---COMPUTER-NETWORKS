# Task B3 — Media and Ethernet Performance (8 marks)

This section needs measured or explicitly simulated results. Keep the provenance of every value clear.

## B3.1 Wired versus Wi-Fi
Measure ping RTT and (where an approved iperf3 endpoint is available) TCP throughput over Ethernet and Wi-Fi. For Wi-Fi record 2.4/5-GHz band if known, signal strength, approximate AP distance, obstacles and user load. Repeat near and farther from the AP. Explain attenuation, interference, shared-medium contention and retransmissions. Do not invent measurements if one medium is unavailable.

## B3.2 Ethernet negotiation
Record negotiated speed, duplex and link state from the OS or switch. In an instructor-approved isolated lab, compare a 100-Mbps and 1-Gbps link or use Packet Tracer to represent them. Never change a production network's speed/duplex settings without approval. A mismatch can produce errors and poor throughput; faulty cable pairs/connectors or excessive channel length may prevent the expected rate.

## B3.3 Delay and loss matrix
Use an isolated simulator or approved lab environment only. Do not inject delay/loss into a live campus/home network. Required examples in the assignment include delay settings of 20, 80 and 150 ms and loss settings of 0%, 1% and 3%; collect at least six combinations. State whether delay is one-way or applied in both directions. Record ping RTT/loss and TCP throughput. Increasing delay increases RTT; loss generally reduces TCP throughput through retransmissions and congestion control. Interactive traffic is sensitive to delay/jitter/loss; bulk transfer may continue more slowly.

## B3.4 Media selection
Compare UTP, fibre and Wi-Fi for a high-density lab, building backbone and temporary event space using distance, capacity, interference, reliability, mobility, cost and maintenance. 5G private network is an alternative for managed mobility but needs compatible devices, spectrum/coverage, radio planning and investment. Label every value as measured, simulated or researched.

Template: `../../evidence/templates/b3_results.csv`.
