"""Basic IPv4 subnet membership check — Task A4.2."""
import ipaddress


def same_subnet(ip1: str, prefix1: int, ip2: str, prefix2: int) -> bool:
    """Return True only when both addresses belong to the same IPv4 network."""
    n1 = ipaddress.ip_network(f"{ip1}/{prefix1}", strict=False)
    n2 = ipaddress.ip_network(f"{ip2}/{prefix2}", strict=False)
    return n1 == n2


if __name__ == "__main__":
    tests = [
        ("192.168.10.25", 24, "192.168.10.50", 24),
        ("192.168.10.25", 24, "192.168.20.50", 24),
        ("10.1.4.8", 16, "10.1.9.2", 16),
    ]
    for a, p, b, q in tests:
        print(f"{a}/{p} and {b}/{q} -> {same_subnet(a, p, b, q)}")

    print(
        "Changed test ->",
        same_subnet("192.168.10.25", 24, "192.168.11.50", 24),
    )
