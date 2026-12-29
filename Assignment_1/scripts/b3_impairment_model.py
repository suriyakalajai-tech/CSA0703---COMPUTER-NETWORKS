"""Analytical delay/loss illustration; not a live network measurement."""
SCENARIOS = [(20, 0.0), (20, 1.0), (80, 1.0), (80, 3.0), (150, 0.0), (150, 3.0)]


def estimate_rtt(one_way_delay_ms: float) -> float:
    """Assume symmetric configured one-way delay in both directions."""
    if one_way_delay_ms < 0:
        raise ValueError("Delay cannot be negative")
    return 2 * one_way_delay_ms


def run():
    print("ANALYTICAL MODEL ONLY — no packets were impaired or transmitted")
    print("one_way_delay_ms,assumed_symmetric_rtt_ms,configured_loss_percent")
    for delay, loss in SCENARIOS:
        print(f"{delay},{estimate_rtt(delay):.1f},{loss:.1f}")


if __name__ == "__main__":
    run()
