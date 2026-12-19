# Routers, Default Gateways, and Longest-Prefix Match

Every router holds a **routing table** mapping destination CIDR prefixes to a **next-hop** gateway. When a packet arrives, the router picks the matching route with the **longest prefix length** (most specific match!):
- `10.20.1.0/24` (prefix `24`) beats `10.0.0.0/8` (prefix `8`) which beats the **default gateway `0.0.0.0/0`** (prefix `0`).

Each router also decrements the packet's **TTL** by `1` and drops the packet if `TTL` hits `0` — preventing infinite routing loops (and enabling `traceroute` to map every hop!).

<!-- page -->

## Complete Worked Example: Longest-Prefix Match

```python
import ipaddress

routes = [
    ("0.0.0.0/0", "isp-gw"),
    ("10.0.0.0/8", "campus-core"),
    ("10.20.1.0/24", "ward-router"),
]

def lookup_route(routes, dst_ip):
    ip = ipaddress.IPv4Address(dst_ip)
    matches = [(ipaddress.IPv4Network(cidr).prefixlen, gw) for cidr, gw in routes if ip in ipaddress.IPv4Network(cidr)]
    return max(matches)[1] if matches else None

print(lookup_route(routes, "10.20.1.55"))  # ward-router (/24 wins!)
print(lookup_route(routes, "10.99.0.1"))   # campus-core (/8 wins!)
print(lookup_route(routes, "8.8.8.8"))     # isp-gw (/0 default!)
```

<!-- page -->

## Missing Default Gateway Trap

**Watch out:**
- **Broken or missing default route (`0.0.0.0/0`):** A workstation can still ping the local printer on `192.168.1.0/24` while *every* internet site fails with "Network unreachable" — always check the default gateway first when local devices work but the internet does not!

## Key Points
- Routers choose the matching route with the **longest CIDR prefix** (most specific subnet).
- `0.0.0.0/0` is the catch-all **default gateway** for destinations outside known local routes.
- Each router decrements `TTL` by `1` and drops packets at `TTL == 0`.
