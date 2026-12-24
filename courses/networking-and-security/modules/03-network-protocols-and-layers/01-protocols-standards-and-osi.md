# Protocols, Standards, and the OSI 7-Layer Model

A **network protocol** is an agreed set of rules for formatting and exchanging messages — just like postal rules (write the recipient's address in the center, put a stamp in the top-right corner). **Standards** bodies (like the IEEE and IETF) publish these rules openly so a Windows laptop, a Linux server, and an iPhone can all talk seamlessly.

To keep networking organized instead of one giant tangled mess, engineers divide communication into **layers**, where each layer does one job and hands its work to the layer below it. The classic teaching map is the **OSI 7-Layer Model** (from bottom wire to top app):
1. **Physical (L1):** bits on cables, fiber light, or radio waves.
2. **Data Link (L2):** local LAN frames, MAC addresses, switches.
3. **Network (L3):** logical addressing and routing across networks (routers).
4. **Transport (L4):** reliable end-to-end delivery and splitting data into segments.
5. **Session (L5):** opening and managing conversations.
6. **Presentation (L6):** data formatting, compression, and encryption.
7. **Application (L7):** user-facing network protocols (web, email, file transfer).

As data moves **down** the layers on the sender, each layer wraps a header around it — called **encapsulation**. On the receiver, each layer peels its own header off moving **up** — called **decapsulation**.

## Worked Example: Encapsulation and Decapsulation Through Layers

```python
def encapsulate(data: str, headers: list[str]) -> str:
    packet = data
    for h in headers:
        packet = f"[{h}|{packet}]"
    return packet

def decapsulate(packet: str) -> list[str]:
    stripped = []
    cur = packet
    while cur.startswith("[") and "|" in cur and cur.endswith("]"):
        inner = cur[1:-1]
        hdr, cur = inner.split("|", 1)
        stripped.append(hdr)
    stripped.append(cur)
    return stripped

wire = encapsulate("GET /", ["L4-HDR", "L3-HDR", "L2-HDR"])
print("on wire:", wire)
print("peeled: ", decapsulate(wire))
```

**Exact output:**
```text
on wire: [L2-HDR|[L3-HDR|[L4-HDR|GET /]]]
peeled:  ['L2-HDR', 'L3-HDR', 'L4-HDR', 'GET /']
```

**Trace:**
1. Starting with application data `"GET /"`, `encapsulate` wraps `L4-HDR`, then `L3-HDR`, then `L2-HDR` on the outside.
2. When the frame arrives, `decapsulate` peels `L2-HDR` first, then `L3-HDR`, then `L4-HDR`, recovering `"GET /"` cleanly at the top.

<!-- page -->

## Why Engineers Still Say "Layer 2" and "Layer 3"

> **Watch out:** Nobody builds real software with seven separate OSI code modules (the internet actually uses the 4-layer TCP/IP model you will see in Lesson 3). However, every networking book, switch manual, and troubleshooting conversation uses OSI layer numbers as shorthand: **"Layer 1"** = cable/Wi-Fi signal, **"Layer 2"** = switch/MAC/VLAN, **"Layer 3"** = router/IP, **"Layer 7"** = app/HTTP.

<!-- page -->

## Key Points

- A **protocol** is a shared rulebook for network messages; open **standards** let different vendors interoperate.
- The **OSI model** has 7 layers (1 Physical -> 7 Application), most commonly referenced as L1 (wire), L2 (MAC/switch), L3 (routing), L4 (transport), and L7 (app).
- **Encapsulation** wraps headers going down on the sender; **decapsulation** strips them going up on the receiver.
