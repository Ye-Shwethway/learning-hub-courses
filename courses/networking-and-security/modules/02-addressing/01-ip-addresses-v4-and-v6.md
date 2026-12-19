# IP Addresses: IPv4 and IPv6

Every device on an IP network needs a logical address:
- **IPv4 (32 bits):** written as four decimal octets `0–255` separated by dots (`192.168.1.20`). Supports `2^32 ≈ 4.3 billion` addresses — long exhausted globally!
- **IPv6 (128 bits):** written as eight 16-bit hex groups (`2001:db8::1`, where `::` compresses consecutive all-zero groups once). Supports `2^128 ≈ 3.4 × 10^38` addresses.
- **Loopback:** `127.0.0.1` (IPv4) and `::1` (IPv6) always mean *"this exact machine (`localhost`)"*.

Python's stdlib **`ipaddress`** module validates and inspects both versions cleanly.

<!-- page -->

## Complete Worked Example

```python
import ipaddress

for s in ("192.168.1.20", "127.0.0.1", "2001:db8::1", "8.8.8.8"):
    ip = ipaddress.ip_address(s)
    print(s, f"v{ip.version}", "private=" + str(ip.is_private), "loopback=" + str(ip.is_loopback))
```

**Output:**
```text
192.168.1.20 v4 private=True loopback=False
127.0.0.1 v4 private=True loopback=True
2001:db8::1 v6 private=True loopback=False
8.8.8.8 v4 private=False loopback=False
```

<!-- page -->

## An IP Address Is NOT an Identity

**Watch out:**
- **Treating an IP address as a user's identity:** In a hospital or home network, 50 staff phones and laptops share **one** public IPv4 address via NAT, and DHCP hands out different private IPs every morning. Banning or trusting a user solely by IP address either locks out the entire clinic or lets the wrong device in! Authenticate users with real credentials/tokens (Module 09).

## Key Points
- IPv4 uses 32 bits (`4 × 0..255`); IPv6 uses 128 bits in hex (`::` compresses zero runs).\n- `127.0.0.1` and `::1` are loopback (`localhost`) addresses.
- An IP address identifies a network interface *right now* — never treat it as a person's identity.
