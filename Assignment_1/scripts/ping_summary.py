"""Summarise ping samples and calculate packet loss — Task B1.4."""
from typing import Optional, Sequence, Tuple

RTT_MS = [4.2, 5.1, 4.8, None, 6.0, 5.4, 4.9, None, 5.2, 4.4]


def summarise(samples: Sequence[Optional[float]]) -> Tuple[float, float]:
    """Return (packet_loss_percent, average_received_rtt_ms)."""
    if not samples:
        raise ValueError("At least one ping sample is required.")
    received = [sample for sample in samples if sample is not None]
    loss = 100.0 * (len(samples) - len(received)) / len(samples)
    average = sum(received) / len(received) if received else 0.0
    return loss, average


if __name__ == "__main__":
    loss, average = summarise(RTT_MS)
    print(f"packet loss {loss:.1f} %")
    print(f"average RTT {average:.2f} ms")

    # The assignment asks to replace exactly one lost probe.
    changed = list(RTT_MS)
    first_missing = changed.index(None)
    changed[first_missing] = 5.0
    changed_loss, changed_average = summarise(changed)
    print(f"after replacing one lost sample: packet loss {changed_loss:.1f} %")
    print(f"average RTT {changed_average:.2f} ms")
