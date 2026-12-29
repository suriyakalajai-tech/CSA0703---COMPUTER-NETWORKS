# B3 Supplement — Delay and Loss Analytical Model

**Status:** Executed deterministic calculation, not a live network impairment experiment.

The script `../../scripts/b3_impairment_model.py` uses the explicitly stated assumption that a configured one-way delay is symmetric in both directions. Therefore:

`Assumed RTT = 2 × one-way delay`

## Executed scenario table

| Configured one-way delay | Assumed symmetric RTT | Configured loss scenario |
|---:|---:|---:|
| 20 ms | 40 ms | 0% |
| 20 ms | 40 ms | 1% |
| 80 ms | 160 ms | 1% |
| 80 ms | 160 ms | 3% |
| 150 ms | 300 ms | 0% |
| 150 ms | 300 ms | 3% |

These are mathematical consequences of the model assumptions, not observed pings. The loss percentages are scenario inputs, not measured packet loss. The model does not calculate throughput and does not claim a TCP performance result.

A real B3 experiment would require an isolated network emulator or approved lab capable of applying delay/loss, then collecting actual ping and iperf3 results. No impairment was injected into a live network.
