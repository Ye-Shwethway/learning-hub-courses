# Host Inspection Tools: `ipconfig`/`ip`, `arp`, `netstat`, `route`

When a computer cannot reach the network, guess-and-reboot wastes time. Four built-in command-line tools show you the live facts on the host itself:
- **`ipconfig` (Windows) / `ip addr` (Linux):** shows your IP address, subnet mask, default gateway, and DNS servers. (Instant check for `169.254.x.x` APIPA!)
- **`arp -a`:** displays the **ARP cache** — the local table mapping neighbor IPv4 addresses on your LAN to their Layer 2 MAC addresses. (**ARP**, Address Resolution Protocol, broadcasts "Who has `192.168.1.1`? Tell me your MAC!").
- **`netstat -ano` (Windows) / `ss -tulnp` (Linux):** lists every open listening port (`0.0.0.0:22`, `127.0.0.1:5432`) and active connection on the machine.
- **`route print` (Windows) / `ip route` (Linux):** displays the host's live routing table and default gateway (`0.0.0.0/0`).

## Worked Example: Parsing `arp -a` Output to Inspect Local Neighbors

```python
arp_output = '''
Interface: 192.168.1.20 --- 0x4
  Internet Address      Physical Address      Type
  192.168.1.1           aa-bb-cc-00-11-22     dynamic
  192.168.1.50          11-22-33-44-55-66     static
'''

table = {}
for line in arp_output.splitlines():
    parts = line.split()
    if len(parts) == 3 and parts[2] in ("dynamic", "static"):
        table[parts[0]] = parts[1].upper().replace("-", ":")

print("ARP cache:", table)
```

**Exact output:**
```text
ARP cache: {'192.168.1.1': 'AA:BB:CC:00:11:22', '192.168.1.50': '11:22:33:44:55:66'}
```

**Trace:**
1. The parser skips the header lines and matches rows with 3 tokens ending in `dynamic` or `static`.
2. It normalizes Windows hyphenated MACs (`aa-bb-cc-...`) into colon-separated uppercase MACs and stores `{ip: mac}` in `table`.

<!-- page -->

## `0.0.0.0` vs `127.0.0.1` in `netstat` / `ss`

> **Watch out:** When reading `netstat` or `ss`, pay close attention to the **bind address**! A service listening on `127.0.0.1:5432` (**loopback**) is reachable *only* from the same computer. A service listening on `0.0.0.0:5432` is listening on **every network interface** — meaning anyone on your LAN (or the public internet on a VPS!) can try to connect to it!

<!-- page -->

## Key Points

- `ipconfig` / `ip addr` checks your IP, mask, gateway, and DNS; `route` / `ip route` shows the routing table.
- `arp -a` shows your local IP-to-MAC mapping table (ARP only works inside your LAN).
- `netstat` / `ss` shows listening ports — `127.0.0.1` means local-only, `0.0.0.0` means all interfaces.
