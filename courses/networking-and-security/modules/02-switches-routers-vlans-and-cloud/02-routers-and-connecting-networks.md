# How Routers Connect Different Networks

A **switch** connects devices *inside* one local network (using MAC addresses). A **router** connects **two or more different networks** together — for example, connecting your home or hospital LAN to your Internet Service Provider's network (the WAN).

Every router has at least two network interfaces (one facing your LAN, one facing the outside WAN or another LAN). When a packet arrives, the router checks which **network** the destination belongs to and forwards the packet toward the right exit interface — or drops it if a security rule forbids it.

Notice how your home "Wi-Fi router" is actually **three devices inside one plastic box**:
1. A **router** (connects your home LAN to your ISP).
2. A **4-port Ethernet switch** (connects wired devices inside your home).
3. A **Wireless Access Point (AP)** (broadcasts Wi-Fi to phones and laptops).

## Worked Example: Switch vs Router Decision

```python
def delivery_mode(src_net: str, dst_net: str) -> str:
    if src_net == dst_net:
        return "local-switch"
    return "via-router"

print("laptop -> printer (same LAN):", delivery_mode("hospital-lan", "hospital-lan"))
print("laptop -> cloud VPS:         ", delivery_mode("hospital-lan", "internet"))
```

**Exact output:**
```text
laptop -> printer (same LAN): local-switch
laptop -> cloud VPS:          via-router
```

**Trace:**
1. When source and destination are on the same network (`hospital-lan`), the packet stays inside the LAN and is delivered directly by the **switch**.
2. When the destination is on a different network (`internet`), the device hands the packet to its **router** (its gateway out of the LAN).

<!-- page -->

## Routers Stop Broadcasts

Unlike switches, **routers do not forward LAN broadcasts** (`FF:FF:FF:FF:FF:FF`). That is essential: if routers forwarded broadcasts, every device on Earth would receive billions of broadcast packets per second from other people's networks!

> **Watch out:** Beginners often confuse a **switch** with a **router**. Remember the simple split: **switches** build a network (connect devices *within* one LAN using MAC addresses); **routers** connect *different* networks together and act as the border gatekeeper between them.

<!-- page -->

## Key Points

- A **switch** moves frames inside one LAN; a **router** moves packets *between* different networks.
- Routers block LAN broadcasts so local chatter never leaks across network boundaries.
- A typical home "Wi-Fi router" combines a router, a switch, and a wireless access point in one box.
