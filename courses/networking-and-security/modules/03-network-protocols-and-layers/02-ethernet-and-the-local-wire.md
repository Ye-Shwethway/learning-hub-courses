# Ethernet: How Frames Move Across the Local Network

**Ethernet** (defined by the IEEE 802.3 standard) is the dominant Layer 2 protocol for wired LANs. Every piece of data traveling across a wired LAN is wrapped inside an **Ethernet frame** with a fixed, simple structure:
- **Destination MAC (6 bytes):** who on this LAN should receive the frame.
- **Source MAC (6 bytes):** who sent it.
- **EtherType (2 bytes):** tells the receiver what protocol is inside the payload (for example, `0x0800` for IPv4 or `0x0806` for ARP).
- **Payload (46 to 1,500 bytes):** the upper-layer packet being carried (1,500 bytes is the standard Ethernet **MTU** — Maximum Transmission Unit).
- **FCS / CRC-32 Trailer (4 bytes):** a mathematical checksum computed over the frame. If even a single bit flips due to cable noise, the receiver's CRC check fails and the corrupted frame is silently dropped.

## Worked Example: Building and Verifying an Ethernet Frame Checksum

```python
import zlib

def build_frame(dst_mac: bytes, src_mac: bytes, ethertype: int, payload: bytes) -> bytes:
    header = dst_mac + src_mac + ethertype.to_bytes(2, "big")
    body = header + payload
    fcs = zlib.crc32(body) & 0xFFFFFFFF
    return body + fcs.to_bytes(4, "big")

def verify_frame(frame: bytes) -> bool:
    if len(frame) < 18:
        return False
    body, fcs_bytes = frame[:-4], frame[-4:]
    expected = zlib.crc32(body) & 0xFFFFFFFF
    return int.from_bytes(fcs_bytes, "big") == expected

f = build_frame(bytes.fromhex("aabbccddeeff"), bytes.fromhex("112233445566"), 0x0800, b"hello")
corrupted = bytearray(f)
corrupted[-5] ^= 0x01  # flip 1 bit in payload
print("valid:", verify_frame(f), "corrupted:", verify_frame(bytes(corrupted)))
```

**Exact output:**
```text
valid: True corrupted: False
```

**Trace:**
1. `build_frame` packs 6-byte destination MAC + 6-byte source MAC + 2-byte big-endian EtherType (`0x0800`) + payload, then appends a 4-byte CRC-32 FCS.
2. `verify_frame(f)` recomputes CRC-32 over everything before the last 4 bytes and matches -> `True`.
3. Flipping just 1 bit (`^= 0x01`) changes the CRC completely, so `verify_frame` immediately returns `False`.

<!-- page -->

## Ethernet Speeds and Full-Duplex

Modern Ethernet runs in **full-duplex** mode (sending and receiving simultaneously on separate twisted wire pairs) at speeds like 100 Mbps (Fast Ethernet), 1 Gbps (Gigabit Ethernet — standard today), or 10 Gbps (data-center uplinks).

> **Watch out:** Ethernet's FCS (CRC-32) detects **accidental bit errors** caused by electrical noise, **not** malicious tampering! An attacker on the wire can alter the payload and simply recompute a matching CRC-32. Protecting against attackers requires cryptographic encryption and authentication (which you will learn later with TLS/HTTPS).

<!-- page -->

## Key Points

- An **Ethernet frame** carries: 6-byte Dst MAC + 6-byte Src MAC + 2-byte EtherType + 46–1,500-byte payload (MTU) + 4-byte CRC-32 FCS.
- **FCS (CRC-32)** catches accidental transmission noise and drops corrupted frames.
- **Full-duplex** wired Ethernet sends and receives simultaneously with no collisions.
