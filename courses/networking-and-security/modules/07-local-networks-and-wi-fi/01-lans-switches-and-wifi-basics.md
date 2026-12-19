# LANs, Switches, MAC Addresses, and Wi-Fi

Inside a single Local Area Network (LAN — like one hospital floor or your home), devices talk at Layer 2 using 48-bit hardware **MAC addresses** (`aa:bb:cc:11:22:33`):
- **ARP** resolves a local IP (`192.168.1.10`) to its MAC address on that LAN.
- An **Ethernet switch** learns which MAC address lives on each physical cable port (`mac_table[src_mac] = in_port`) and forwards frames only out the matching port (flooding all other ports only if the destination MAC is unknown).
- **Wi-Fi (WPA2 / WPA3)** encrypts radio frames between your device and the Access Point (AP).

<!-- page -->

## Complete Worked Example: Learning Switch Forwarding

```python
def switch_forward(mac_table, in_port, src_mac, dst_mac, all_ports):
    mac_table[src_mac] = in_port
    if dst_mac in mac_table:
        return [mac_table[dst_mac]]
    return [p for p in all_ports if p != in_port]

tbl = {}
print(switch_forward(tbl, 1, "aa:01", "bb:02", [1, 2, 3]))  # [2, 3] (flood unknown dst)
print(switch_forward(tbl, 2, "bb:02", "aa:01", [1, 2, 3]))  # [1]    (learned aa:01 on port 1!)
```

<!-- page -->

## MAC Addresses Stay Local

**Watch out:**
- **Assuming a website or cloud VPS can see your laptop's MAC address:** **MAC addresses do NOT leave the local network!** When a packet crosses your hospital router toward the internet, the router strips the Layer-2 Ethernet frame (replacing your laptop's MAC with the router's own WAN MAC). Only devices on your immediate local subnet ever see your MAC address.

## Key Points
- Switches forward frames within a LAN using MAC addresses; routers forward packets *between* networks using IP addresses.
- MAC addresses are local to one link hop — they never cross routers onto the public internet.
