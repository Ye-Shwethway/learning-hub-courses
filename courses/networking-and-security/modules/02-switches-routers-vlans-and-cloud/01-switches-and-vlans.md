# How Switches and VLANs Organize a Local Network

A **switch** is the traffic controller at the center of a local network (LAN). Unlike an old dumb **hub** (which shouted every incoming frame out of every port), a switch is smart: it keeps a **MAC address table** that records which MAC address is plugged into which physical port.

How a switch works on every incoming frame:
1. **Learn:** Look at the frame's *source* MAC address and record `source_mac -> incoming_port` in its table.
2. **Forward (or Flood):** Look up the *destination* MAC address:
   - If it is `FF:FF:FF:FF:FF:FF` (broadcast) or not in the table yet, **flood** it out every port *except* the incoming port.
   - If it IS in the table, **forward** it strictly to that single destination port!

A **VLAN (Virtual Local Area Network)** lets a managed switch split one physical switch into multiple isolated logical networks — for example, putting Hospital Staff PCs on `VLAN 10` and Guest Wi-Fi on `VLAN 20`. Devices in `VLAN 10` cannot even see broadcasts from `VLAN 20` without going through a router.

## Worked Example: Simulating a Learning Switch

```python
mac_table = {}

def process_frame(in_port: int, src_mac: str, dst_mac: str, all_ports: list[int]) -> list[int]:
    mac_table[src_mac] = in_port
    if dst_mac == "FF:FF:FF:FF:FF:FF" or dst_mac not in mac_table:
        return [p for p in all_ports if p != in_port]
    return [mac_table[dst_mac]]

ports = [1, 2, 3, 4]
print("1st frame (unknown dst):", process_frame(1, "AA:01", "BB:02", ports))
print("2nd frame (reply):      ", process_frame(2, "BB:02", "AA:01", ports))
print("3rd frame (known dst):  ", process_frame(1, "AA:01", "BB:02", ports))
```

**Exact output:**
```text
1st frame (unknown dst): [2, 3, 4]
2nd frame (reply):       [1]
3rd frame (known dst):   [2]
```

**Trace:**
1. Frame 1 arrives on port 1 from `AA:01`. The switch learns `AA:01 -> port 1`, doesn't know `BB:02` yet, and floods ports `[2, 3, 4]`.
2. Frame 2 arrives on port 2 from `BB:02` replying to `AA:01`. The switch learns `BB:02 -> port 2` and forwards directly to `[1]`.
3. Frame 3 from `AA:01` to `BB:02` now goes straight to `[2]` — zero wasted traffic on ports 3 and 4!

<!-- page -->

## Why VLANs Matter for Security and Performance

Without VLANs, plugging a guest tablet and a medical records server into the same office switch puts them in the same broadcast domain. With VLANs, you isolate Guest, Staff, and IoT/Printers on the exact same switch hardware — saving money on extra switches while keeping untrusted devices separated.

> **Watch out:** Putting two devices into different VLANs (`VLAN 10` vs `VLAN 20`) stops them from talking directly through the switch — even if they are plugged into neighboring ports on the same box! If `VLAN 10` genuinely needs to reach a service in `VLAN 20`, traffic must pass through a **router** (which can inspect and filter it).

<!-- page -->

## Key Points

- A **switch** learns `MAC -> port` from source addresses and forwards unicast frames directly to the destination port.
- Unknown destinations and broadcasts (`FF:FF:FF:FF:FF:FF`) are flooded to all ports except the incoming port.
- **VLANs** divide one physical switch into separate isolated broadcast domains (e.g., Staff vs Guest vs IoT).
