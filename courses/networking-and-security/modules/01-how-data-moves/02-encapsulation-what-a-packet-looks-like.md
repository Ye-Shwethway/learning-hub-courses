# Encapsulation, IPv4 Headers, and Checksums

As a message moves down the stack, each layer wraps the layer above it in its own **header** (**encapsulation**):

```text
[ Ethernet Header | IPv4 Header (20 B) | TCP Header (20 B) | HTTP Data ]
```

A standard 20-byte IPv4 header packs binary fields in **network byte order (big-endian, `!` in Python's `struct`)**:
- Byte 0: high nibble = **version** (`4`), low nibble = **IHL** (header length in 32-bit words, `5` = `20` bytes) → `0x45`.
- Bytes 2–3: total length.
- Byte 8: **TTL** (hop limit).
- Byte 9: **protocol** (`6` = TCP, `17` = UDP).
- Bytes 10–11: **16-bit one's-complement header checksum**.
- Bytes 12–15: source IPv4; Bytes 16–19: destination IPv4.

<!-- page -->

## Complete Worked Example: Parsing a Real 20-Byte IPv4 Header & Verifying Its Checksum

```python
import ipaddress
import struct

raw = bytes.fromhex("4500003c1c4640004006b1e6ac100a63ac100a0c")
ver_ihl, tos, total_len, ident, flags_frag, ttl, proto, cksum, src, dst = struct.unpack("!BBHHHBBH4s4s", raw)
version = ver_ihl >> 4
ihl_bytes = (ver_ihl & 0x0F) * 4

def internet_checksum(data):
    if len(data) % 2 == 1:
        data += b"\x00"
    total = sum(struct.unpack(f"!{len(data)//2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (~total) & 0xFFFF

print(version, ihl_bytes, ttl, proto, str(ipaddress.IPv4Address(src)), str(ipaddress.IPv4Address(dst)))
# 4 20 64 6 172.16.10.99 172.16.10.12
print(hex(internet_checksum(raw)))  # 0x0 (valid header checksum verifies to 0!)
```

Notice that running `internet_checksum` over a valid header *including* its checksum field (`0xb1e6`) yields **`0x0`**!

<!-- page -->

## Endianness & Bitwise Traps

**Watch out:**
- **Using native `<` instead of network `!` byte order in `struct.unpack`:** On x86/Windows (little-endian), `struct.unpack("<H", b"\u0000<")` reads `15360` instead of `60`! Network protocols ALWAYS use big-endian **`!`**.

## Key Points
- Encapsulation wraps application data in Transport, Internet, and Link headers.
- Network headers use big-endian (**`!`**) byte order in Python's `struct`.
- The 16-bit one's-complement Internet checksum folds carries back into 16 bits and verifies a valid header to `0x0`.
