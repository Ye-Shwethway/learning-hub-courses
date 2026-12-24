# Packets, Collisions, Broadcasts, and Wireless Intro

Networks do **not** send an entire 50 MB photo in one giant unbroken stream. Instead, the sending device slices the file into small, bite-sized chunks called **packets** (on a local Ethernet wire, these envelopes are also called **frames**). Each packet carries:
- A **header** (who sent it, who should receive it, and its sequence number).
- A **payload** (a slice of your actual data, typically up to ~1,500 bytes on Ethernet).
- A **trailer** (a small error-check code so the receiver can tell if electrical noise corrupted any bits).

Why slice data into packets? Because dozens of devices can share the same cable or Wi-Fi channel cleanly — if one packet gets corrupted, only that tiny piece is resent instead of the entire file.

On a local network, a device can address a frame in three ways:
- **Unicast:** sent to one specific MAC address.
- **Broadcast:** sent to the special address `FF:FF:FF:FF:FF:FF`, meaning **every** device on the local network receives and inspects it.
- **Multicast:** sent to a subscribed group of devices.

## Worked Example: Slicing a Message into Numbered Packets

```python
def slice_into_packets(message: bytes, max_payload: int) -> list[dict]:
    packets = []
    seq = 0
    for offset in range(0, len(message), max_payload):
        chunk = message[offset : offset + max_payload]
        packets.append({"seq": seq, "size": len(chunk), "payload": chunk})
        seq += 1
    return packets

pkts = slice_into_packets(b"HospitalLabReport", max_payload=6)
for p in pkts:
    print(p["seq"], p["size"], p["payload"])
```

**Exact output:**
```text
0 6 b'Hospit'
1 6 b'alLabR'
2 5 b'eport'
```

**Trace:**
1. The 17-byte message `b"HospitalLabReport"` is sliced into chunks of at most 6 bytes.
2. Packet 0 carries 6 bytes (`b'Hospit'`), packet 1 carries 6 bytes (`b'alLabR'`), and packet 2 carries the remaining 5 bytes (`b'eport'`).
3. Because each packet has a sequence number (`seq`), the receiver can reassemble the exact original message even if packets arrive out of order.

<!-- page -->

## Collisions and Shared Wireless Airwaves

On older wired hubs (and on **Wi-Fi**, where radio waves are a shared medium), two devices transmitting at the exact same instant cause a **collision** — their signals garble each other and both must back off and retry. Modern wired **switches** eliminate wired collisions by giving every cable its own full-duplex lane, whereas Wi-Fi devices still take turns listening before talking because everyone shares the same radio airwaves.

> **Watch out:** Too many **broadcast packets** (`FF:FF:FF:FF:FF:FF`) slow down a network because every single device on the LAN must wake up and inspect every broadcast. Splitting a huge network into smaller segments (which you will learn next with switches and VLANs) keeps broadcast traffic contained.

<!-- page -->

## Key Points

- Large messages are sliced into small **packets** (header + payload + error-check trailer) so devices can share links fairly and resend only lost pieces.
- **Unicast** targets one device; **broadcast** (`FF:FF:FF:FF:FF:FF`) goes to every device on the LAN.
- Modern wired switches eliminate collisions; **Wi-Fi** shares radio airwaves, so wireless devices still coordinate turns.
