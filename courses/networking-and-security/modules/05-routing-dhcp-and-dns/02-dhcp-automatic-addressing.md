# DHCP: How Devices Get IP Addresses Automatically

Typing an IP address, subnet mask, default gateway, and DNS server by hand on 50 phones and laptops would be slow and error-prone. **DHCP (Dynamic Host Configuration Protocol)** hands out all four settings automatically the moment a device plugs in or joins Wi-Fi!

A DHCP server manages a pool of available addresses called a **scope** (for example, `192.168.1.100` to `192.168.1.200`) and lends each address for a temporary **lease** time (such as 24 hours). The 4-step handshake is famously remembered as **DORA**:
1. **Discover:** new client broadcasts "Is there a DHCP server out here?"
2. **Offer:** DHCP server replies "You can borrow `192.168.1.100`."
3. **Request:** client replies "Great, I'll take `192.168.1.100`."
4. **Acknowledge:** server confirms the lease and sends the mask, gateway, and DNS server.

For servers and printers that should always keep the same IP, administrators either assign a **static IP** outside the DHCP scope or create a **DHCP reservation** tied to the device's MAC address.

## Worked Example: Simulating a DHCP Scope and Reservations

```python
def allocate_ip(mac: str, pool: list[str], leases: dict[str, str], reservations: dict[str, str]) -> str | None:
    if mac in reservations:
        leases[mac] = reservations[mac]
        return reservations[mac]
    if mac in leases:
        return leases[mac]
    used = set(leases.values()) | set(reservations.values())
    for ip in pool:
        if ip not in used:
            leases[mac] = ip
            return ip
    return None

pool = ["192.168.1.100", "192.168.1.101", "192.168.1.102"]
reservations = {"PR:IN:TR": "192.168.1.50"}
leases = {}

print("printer:", allocate_ip("PR:IN:TR", pool, leases, reservations))
print("phone1: ", allocate_ip("AA:01", pool, leases, reservations))
print("phone2: ", allocate_ip("BB:02", pool, leases, reservations))
```

**Exact output:**
```text
printer: 192.168.1.50
phone1:  192.168.1.100
phone2:  192.168.1.101
```

**Trace:**
1. The printer matches its MAC reservation and always receives `192.168.1.50`.
2. `phone1` and `phone2` receive the first two free addresses from the DHCP scope (`192.168.1.100` and `192.168.1.101`).

<!-- page -->

## APIPA (`169.254.x.x`) and Rogue DHCP Servers

If a client broadcasts DHCP Discover and gets **no reply**, Windows and macOS automatically assign themselves an **APIPA** link-local address in `169.254.0.0/16` — a dead giveaway when troubleshooting that the DHCP server is unreachable!

> **Watch out:** Never plug a second home router into an office LAN with its own DHCP server still turned on! A **rogue DHCP server** hands out the wrong gateway and breaks internet access for whichever unlucky staff devices answer it first. And never put a static server IP *inside* the active DHCP pool without excluding it — that causes duplicate IP conflicts.

<!-- page -->

## Key Points

- **DHCP** automatically gives devices an IP, subnet mask, default gateway, and DNS server via **DORA** (Discover, Offer, Request, Acknowledge).
- Addresses are lent from a **scope** for a **lease** duration; use **DHCP reservations** (by MAC) or excluded static IPs for servers and printers.
- Seeing a `169.254.x.x` (**APIPA**) address means DHCP failed to respond.
