# Routers, Default Gateways, and Reading a Routing Table

In Module 04 you learned how to tell whether two IP addresses sit in the same subnet. When your laptop (`192.168.1.20/24`) sends a packet to `8.8.8.8`, it checks its **routing table** — a lookup list of destination networks and the next hop to reach them.

Because `8.8.8.8` is NOT in `192.168.1.0/24`, the laptop matches the catch-all **default route** (`0.0.0.0/0`), which points to its **default gateway** (your router's LAN IP, such as `192.168.1.1`).

When multiple routes match a destination IP, routers always pick the **longest prefix match** — the most specific route (for example, a `/26` route beats a `/16` route, which beats `0.0.0.0/0`). Routes are entered either manually (**static routing**, common on small networks) or learned automatically between routers (**dynamic routing**, used across the internet).

## Worked Example: Longest-Prefix Routing Table Lookup

```python
import ipaddress

routes = [
    ("0.0.0.0/0", "192.168.1.1", "default-gateway"),
    ("10.0.0.0/8", "192.168.1.254", "office-vpn"),
    ("10.0.5.0/24", "192.168.1.250", "lab-router"),
]

def lookup_route(dst_ip: str) -> tuple[str, str]:
    addr = ipaddress.IPv4Address(dst_ip)
    matches = []
    for cidr, gw, label in routes:
        net = ipaddress.IPv4Network(cidr)
        if addr in net:
            matches.append((net.prefixlen, gw, label))
    matches.sort(reverse=True)
    _, gw, label = matches[0]
    return gw, label

for ip in ("8.8.8.8", "10.0.1.9", "10.0.5.12"):
    print(ip, "->", lookup_route(ip))
```

**Exact output:**
```text
8.8.8.8 -> ('192.168.1.1', 'default-gateway')
10.0.1.9 -> ('192.168.1.254', 'office-vpn')
10.0.5.12 -> ('192.168.1.250', 'lab-router')
```

**Trace:**
1. `8.8.8.8` matches only `0.0.0.0/0` (prefix 0) -> sent to `default-gateway` (`192.168.1.1`).
2. `10.0.1.9` matches `/0` and `/8`; longest prefix `/8` wins -> `office-vpn`.
3. `10.0.5.12` matches `/0`, `/8`, and `/24`; longest prefix `/24` wins -> `lab-router`.

<!-- page -->

## Missing or Wrong Default Gateway

> **Watch out:** If a workstation can ping other computers on the same LAN (`192.168.1.x`) but cannot reach **anything** on the internet, the #1 suspect is a missing or mistyped **default gateway** (or a gateway IP that isn't inside the workstation's own subnet!).

<!-- page -->

## Key Points

- Every host and router consults a **routing table** to pick the next hop for each packet.
- **Longest prefix match** always wins: `/24` beats `/16`, which beats the default route `0.0.0.0/0`.
- The **default gateway** is your LAN router's IP address — your exit door to all outside networks.
