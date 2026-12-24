# TCP Reliability (Handshake) vs UDP Speed

At the **Transport layer** (TCP/IP Layer 3 / OSI Layer 4), applications choose between two protocols depending on whether they value **perfection** or **raw speed**:

- **TCP (Transmission Control Protocol):** connection-oriented and reliable. Before sending data, client and server perform a **three-way handshake**:
  1. Client sends **`SYN`** (synchronize — "let's connect, starting at seq 100").
  2. Server replies **`SYN-ACK`** ("agreed, I'm starting at seq 500, I expect 101 next").
  3. Client sends **`ACK`** ("got it, connection open!").
  TCP numbers every byte, acknowledges receipt, reorders out-of-order packets, and retransmits lost ones. Used for web pages (HTTP/HTTPS), SSH, and file transfers.
- **UDP (User Datagram Protocol):** connectionless and lightweight (just an 8-byte header). No handshake, no retransmissions — if a packet drops, it stays dropped. Ideal for live voice/video calls, online games, and tiny DNS queries where waiting for a retransmit would be worse than skipping one frame.

## Worked Example: Modeling the TCP Three-Way Handshake and UDP Header

```python
import struct

def tcp_handshake(client_isn: int, server_isn: int) -> list[dict]:
    return [
        {"step": "SYN", "seq": client_isn, "ack": 0},
        {"step": "SYN-ACK", "seq": server_isn, "ack": client_isn + 1},
        {"step": "ACK", "seq": client_isn + 1, "ack": server_isn + 1},
    ]

for msg in tcp_handshake(100, 500):
    print(msg)

# Pack an 8-byte UDP header: src_port=53000, dst_port=53, length=28, checksum=0
udp_hdr = struct.pack("!HHHH", 53000, 53, 28, 0)
print("udp header bytes:", len(udp_hdr), "unpacked:", struct.unpack("!HHHH", udp_hdr))
```

**Exact output:**
```text
{'step': 'SYN', 'seq': 100, 'ack': 0}
{'step': 'SYN-ACK', 'seq': 500, 'ack': 101}
{'step': 'ACK', 'seq': 101, 'ack': 501}
udp header bytes: 8 unpacked: (53000, 53, 28, 0)
```

**Trace:**
1. The TCP handshake increments each side's sequence number by 1 (`100 -> 101`, `500 -> 501`) to confirm both directions work before any application bytes flow.
2. `struct.pack("!HHHH", ...)` packs four 16-bit big-endian unsigned integers into an exact 8-byte UDP header.

<!-- page -->

## Choosing TCP vs UDP

> **Watch out:** Do not assume UDP is "broken" just because it lacks retransmissions! For a live Zoom/hospital telehealth video call, retransmitting a 200ms-old audio frame would cause stuttering — dropping the late frame and playing the *current* frame is the right engineering choice.

<!-- page -->

## Key Points

- **TCP** establishes a connection via the **3-way handshake** (`SYN` -> `SYN-ACK` -> `ACK`) and guarantees ordered, lossless delivery.
- **UDP** sends lightweight 8-byte-header datagrams with no handshake and no retransmission — best for low-latency audio/video and quick DNS lookups.
