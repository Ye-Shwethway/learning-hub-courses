# Packets and the TCP/IP Layers

Networks never send a 5 MB chest X-ray or web page as one giant unbroken stream. Instead, your computer slices data into small numbered chunks called **packets** (typically ~1,460 bytes of payload each so the whole Ethernet frame fits inside a 1,500-byte MTU). If one packet gets dropped on busy Wi-Fi, only that one slice is resent.

In real-world networking, we reason with the practical **4-layer TCP/IP model**:
1. **Application** (HTTP, DNS, SSH) — what your app actually says.
2. **Transport** (TCP, UDP) — ports, ordering, and reliability.
3. **Internet** (IPv4, IPv6) — logical addresses and routing across networks.
4. **Link** (Ethernet, Wi-Fi) — moving frames one hop across a local cable or radio link.

<!-- page -->

## Complete Worked Example: Packetizing a 4,000-Byte Message

Suppose a clinic workstation sends a `4000`-byte JSON lab report with a `1460`-byte max payload per packet:
- Packet 0: bytes `0..1459` (`1460` bytes)
- Packet 1: bytes `1460..2919` (`1460` bytes)
- Packet 2: bytes `2920..3999` (`1080` bytes)
- Total: `3` packets (`1460 + 1460 + 1080 = 4000`).

```python
import math

def packet_sizes(total_bytes, max_payload=1460):
    if total_bytes <= 0:
        return []
    full, rem = divmod(total_bytes, max_payload)
    sizes = [max_payload] * full
    if rem:
        sizes.append(rem)
    return sizes

print(packet_sizes(4000))  # [1460, 1460, 1080]
```

<!-- page -->

## Layer-Confusion Trap

**Watch out:**
- **Blaming "the internet" without isolating the layer:** If your hospital workstation cannot reach your cloud VPS, test bottom-up: Link (is Wi-Fi/Ethernet up?) → Internet (can you reach the router/IP?) → Transport (is port 443 open?) → Application (is DNS or HTTP failing?). Mixing layers turns a 30-second diagnosis into an hour of guessing.

## Key Points
- Data travels in small **packets** (usually capped by a 1,500-byte Ethernet MTU).
- The 4 practical TCP/IP layers are **Link → Internet → Transport → Application**.
- Troubleshooting works best layer by layer from the bottom up.
