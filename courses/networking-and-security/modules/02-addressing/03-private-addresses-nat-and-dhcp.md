# Private Addresses, NAT, and DHCP

Because public IPv4 addresses are scarce, RFC 1918 reserves three **private ranges** that every home and hospital can reuse internally (and routers never forward them onto the public internet):
- `10.0.0.0/8` (common in hospitals & cloud VPCs)
- `172.16.0.0/12`
- `192.168.0.0/16` (common on home routers)

Two router services make private LANs effortless:
- **DHCP:** automatically leases a private IP, subnet mask, default gateway, and DNS server to every device that joins.
- **NAT (Network Address Translation):** rewrites outgoing private `(src_ip, src_port)` to the router's single public IP + a temporary port, recording the mapping in a NAT table so replies return to the right laptop!

<!-- page -->

## Complete Worked Example: NAT Translation Table

```python
nat_table = {}
public_ip = "203.0.113.5"

def nat_outbound(private_ip, private_port, next_port):
    nat_table[next_port] = (private_ip, private_port)
    return (public_ip, next_port)

print(nat_outbound("192.168.1.15", 54321, 40001))  # ('203.0.113.5', 40001)
print(nat_table[40001])                            # ('192.168.1.15', 54321)
```

When the cloud VPS replies to `203.0.113.5:40001`, the router checks `nat_table[40001]` and delivers the packet back to `192.168.1.15:54321`.

<!-- page -->

## NAT Is NOT a Firewall

**Watch out:**
- **Confusing NAT with a firewall:** NAT's job is *address translation* — it happens to drop unsolicited inbound IPv4 packets only because no table entry exists. It does **not** filter malicious outbound traffic, does **not** protect internal lateral movement between staff devices, and does **not** apply to IPv6 (where every device has a globally routable address and relies on a real **stateful firewall**!).

## Key Points
- RFC 1918 private ranges (`10/8`, `172.16/12`, `192.168/16`) are reused inside LANs and never routed on the public internet.
- DHCP leases IPs automatically; NAT maps `(private_ip, port) ↔ (public_ip, mapped_port)`.
- NAT is an address translator, **not** a security firewall.
