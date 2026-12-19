# TCP Reliability and the 3-Way Handshake

IP only provides "best-effort" delivery — packets can arrive out of order, duplicated, or vanish completely. **TCP (Transmission Control Protocol)** builds a reliable, ordered byte stream on top of IP using:
1. **The 3-way handshake** before any data flows:
   - Client → Server: **`SYN`** (`seq = 100`)
   - Server → Client: **`SYN-ACK`** (`seq = 300`, `ack = 101`)
   - Client → Server: **`ACK`** (`seq = 101`, `ack = 301`)
2. **Sequence numbers & ACKs:** every byte is numbered; missing segments trigger automatic **retransmission**.

<!-- page -->

## Complete Worked Example: Reassembling Out-of-Order TCP Segments

```python
segments = [(10, b"world"), (0, b"hello "), (6, b"new ")]
ordered = sorted(segments, key=lambda s: s[0])
stream = b"".join(payload for _, payload in ordered)
print(stream)  # b'hello new world'
```

Even though packets arrived in order `10 → 0 → 6`, TCP's sequence numbers reassemble the exact original stream!

<!-- page -->

## Connection Refused vs Timeout Trap

**Watch out:**
- **Diagnosing `Connection refused` vs `Connection timed out`:**
  - **`Connection refused` (instant `RST`):** packets reached the server, yet no program is listening on that port (e.g. web server crashed).
  - **`Connection timed out` (hangs for seconds):** packets are being silently dropped by a firewall or unreachable route!

## Key Points
- TCP establishes connections with a 3-way handshake (`SYN` → `SYN-ACK` → `ACK`), costing 1 RTT.
- Sequence numbers and ACKs guarantee ordered, lossless delivery.
- `Connection refused` = host alive, port closed; `Timeout` = firewall drop or broken route.
