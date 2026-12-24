# Infrastructure, Topologies, and MAC Addresses

**Network infrastructure** is the physical foundation that carries data between devices: cables, wireless radios, network cards, switches, and routers.

The physical shape in which devices are wired together is called the **network topology**:
- **Star topology** (the standard in modern LANs): every device connects by its own cable to a central **switch**. If one cable breaks, only that one device goes offline.
- **Bus / Ring topologies** (older designs): devices share a single backbone cable or loop, so one break can take down the whole segment.
- **Mesh topology**: devices have multiple redundant links to each other (used for high-reliability backbones and modern home Wi-Fi mesh kits).

Every device connects to the network through a **Network Interface Card (NIC)** — wired Ethernet or Wi-Fi. Burned into every NIC at the factory is a globally unique 48-bit hardware identifier called a **MAC address** (Media Access Control address), written as six pairs of hexadecimal digits such as `00:1A:2B:3C:4D:5E`. The first 3 bytes (the **OUI**) identify the manufacturer; the last 3 bytes identify that specific card.

## Worked Example: Parsing and Validating a MAC Address

```python
def parse_mac(mac: str) -> tuple[str, str]:
    cleaned = mac.strip().upper().replace("-", ":")
    parts = cleaned.split(":")
    if len(parts) != 6 or any(len(p) != 2 for p in parts):
        raise ValueError("invalid MAC format")
    for p in parts:
        int(p, 16)  # verify valid hexadecimal
    oui = ":".join(parts[:3])
    nic_id = ":".join(parts[3:])
    return oui, nic_id

oui, nic = parse_mac("00-1a-2b-3c-4d-5e")
print(f"OUI={oui} NIC={nic}")
```

**Exact output:**
```text
OUI=00:1A:2B NIC=3C:4D:5E
```

**Trace:**
1. `parse_mac` normalizes hyphens (`-`) to colons (`:`) and uppercases all hex characters.
2. It verifies there are exactly 6 two-character hexadecimal octets (6 bytes = 48 bits).
3. The first three bytes (`00:1A:2B`) are the manufacturer OUI; the last three (`3C:4D:5E`) identify the individual network card.

<!-- page -->

## Cables and MAC Address Scope

Modern wired LANs use **twisted-pair copper cable** (such as Cat 5e or Cat 6, reliable up to 100 meters) for desks and **fiber-optic cable** (pulses of light over glass) for longer runs between buildings or floors because fiber is immune to electrical interference.

> **Watch out:** A **MAC address** is only used inside your **local network** (LAN). When your data leaves your home or office router toward the internet, your laptop's MAC address is stripped off and replaced with the router's MAC address for the next hop. MAC addresses do **not** travel across the internet.

<!-- page -->

## Key Points

- **Star topology** connects every device to a central switch so a single bad cable isolates only one device.
- Every network interface (NIC) has a 48-bit **MAC address** (`XX:XX:XX:XX:XX:XX`): 3-byte manufacturer OUI + 3-byte device ID.
- Twisted-pair copper (Cat 5e/6) serves short desk runs (≤100 m); fiber-optic serves long distances and high-interference paths.
- MAC addresses stay strictly inside the local network — they do not cross routers onto the internet.
