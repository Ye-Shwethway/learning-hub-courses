# UDP and When Dropping Packets Is Better

**UDP (User Datagram Protocol)** skips handshakes, sequence numbers, and retransmissions. Its entire header is just **8 bytes** (`!HHHH`: `src_port`, `dst_port`, `length`, `checksum` where `length = 8 + len(payload)`).

Why would anyone want an *unreliable* protocol?
- **Real-time video/voice calls (telemedicine!):** Waiting 200 ms to retransmit a lost 20 ms audio frame freezes the entire call (**head-of-line blocking**). Skipping one tiny glitch keeps the conversation live!
- **DNS lookups:** A single request packet and single reply packet — no 3-way handshake overhead needed.

<!-- page -->

## Complete Worked Example: Packing & Unpacking an 8-Byte UDP Header

```python
import struct

payload = b"hello"
udp_header = struct.pack("!HHHH", 54321, 53, 8 + len(payload), 0)
packet = udp_header + payload
src_p, dst_p, length, cksum = struct.unpack("!HHHH", packet[:8])
print(src_p, dst_p, length, packet[8:])  # 54321 53 13 b'hello'
```

<!-- page -->

## Choosing the Wrong Transport Trap

**Watch out:**
- **Using UDP for file transfers or medical records without an application-level reliability layer:** UDP silently drops packets when a router buffer fills — never use raw UDP when every byte must arrive intact (use TCP or QUIC/HTTP3!).

## Key Points
- UDP has an 8-byte header (`!HHHH`), zero handshake, and no automatic retransmission.
- Prefer UDP for low-latency real-time audio/video and single-packet DNS; prefer TCP for reliable transfers.
