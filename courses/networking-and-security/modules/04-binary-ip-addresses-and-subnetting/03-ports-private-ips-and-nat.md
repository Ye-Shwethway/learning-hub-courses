# Ports, Private Addresses, and NAT

An IP address gets a packet to the right **computer**, but one computer can run a web server, SSH, and a database all at the same time. A **port number** (`0` to `65535`) identifies the exact **program** on that computer (just like an apartment number at a street address). Well-known ports include `22` (SSH), `53` (DNS), `80` (HTTP), and `443` (HTTPS).

To stretch IPv4's limited address space, three ranges are reserved as **private IP addresses** (RFC 1918) that anyone can reuse inside their own LAN:
- `10.0.0.0/8` (large organizations)
- `172.16.0.0/12` (medium networks / Docker)
- `192.168.0.0/16` (homes & small offices)

Private IPs are **not routable on the public internet**. So how does `192.168.1.20` load a website? Through **NAT (Network Address Translation)** on your router! Your router replaces your private source IP+port with its own **public IP** and a temporary port, records the mapping in a NAT table, and translates replies back to `192.168.1.20`.

## Worked Example: Simulating a Router NAT Table

```python
import ipaddress

nat_table = {}
public_ip = "203.0.113.5"
next_port = 50000

def outbound_nat(private_ip: str, private_port: int) -> tuple[str, int]:
    global next_port
    if not ipaddress.IPv4Address(private_ip).is_private:
        return private_ip, private_port
    pub_port = next_port
    next_port += 1
    nat_table[pub_port] = (private_ip, private_port)
    return public_ip, pub_port

p1 = outbound_nat("192.168.1.20", 51234)
p2 = outbound_nat("192.168.1.21", 51234)
print("mapped:", p1, p2)
print("reply on 50001 goes to:", nat_table[50001])
```

**Exact output:**
```text
mapped: ('203.0.113.5', 50000) ('203.0.113.5', 50001)
reply on 50001 goes to: ('192.168.1.21', 51234)
```

**Trace:**
1. Two different laptops on the LAN both happened to pick local port `51234`.
2. NAT maps them to the same public IP `203.0.113.5` with distinct public ports `50000` and `50001`.
3. When a reply arrives for `203.0.113.5:50001`, the router checks `nat_table[50001]` and delivers it cleanly to `192.168.1.21:51234`.

<!-- page -->

## NAT Is Not a Firewall

> **Watch out:** **NAT is NOT a firewall!** Because NAT only forwards replies that match an entry in its table, it accidentally blocks unsolicited inbound traffic — which fools people into thinking NAT equals security. NAT does nothing to stop malicious *outbound* connections, compromised LAN devices, or an accidentally port-forwarded service. Always use a real firewall alongside NAT.

<!-- page -->

## Key Points

- **Port numbers** (`0–65535`) direct packets to the right application on a host (`22` SSH, `53` DNS, `80` HTTP, `443` HTTPS).
- **Private IP ranges** (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) are reused inside LANs and cannot travel directly on the public internet.
- **NAT** translates many private LAN devices behind one public IP using a port-mapping table — it saves IPv4 addresses, but it is **not** a substitute for a firewall.
