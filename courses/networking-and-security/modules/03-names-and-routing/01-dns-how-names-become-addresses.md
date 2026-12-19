# DNS: How Names Become IP Addresses

**DNS (Domain Name System)** is the internet's phonebook: it turns human names like `clinic.example.org` into IP addresses like `93.184.216.34`.

When you type `clinic.example.org` for the first time (cold cache):
1. Your laptop asks its **recursive resolver** (e.g. hospital DNS, `1.1.1.1`, or `8.8.8.8`).
2. Resolver asks a **Root server (`.`)** → *"Ask the `.org` TLD server."*
3. Resolver asks the **`.org` TLD server** → *"Ask `example.org`'s authoritative nameserver."*
4. Resolver asks the **authoritative nameserver** → **`93.184.216.34` (TTL 300s)**.
5. Resolver caches the answer for 300 seconds and hands it to your laptop!

On the wire, every DNS message begins with a **12-byte header** (`!HHHHHH`): `txid, flags, qdcount, ancount, nscount, arcount`, followed by the domain encoded as length-prefixed labels (`b'\x06clinic\x07example\x03org\x00'`).

<!-- page -->

## Complete Worked Example: Building a DNS Query Header & QNAME

```python
import struct

def encode_qname(domain):
    parts = [p.encode("ascii") for p in domain.strip(".").split(".")]
    return b"".join(bytes([len(p)]) + p for p in parts) + b"\x00"

header = struct.pack("!HHHHHH", 0x1234, 0x0100, 1, 0, 0, 0)
qname = encode_qname("clinic.example.org")
print(len(header), qname)
# 12 b'\x06clinic\x07example\x03org\x00'
```

<!-- page -->

## "The Website Is Down" DNS Trap

**Watch out:**
- **Blaming your VPS when DNS is broken:** If `clinic.example.org` fails to load, yet `https://<vps-ip>` responds, your server is alive — DNS resolution or a wrong `A` record is the culprit! Always test name resolution separately from IP connectivity.

## Key Points
- Recursive DNS resolution walks **Root → TLD → Authoritative** and caches the answer for `TTL` seconds.
- A DNS wire header is 12 bytes (`!HHHHHH`), and domain names use length-prefixed labels ending in `0x00`.
