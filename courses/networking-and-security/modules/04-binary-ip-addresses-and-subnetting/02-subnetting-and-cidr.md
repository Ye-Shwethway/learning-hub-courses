# Subnets, Masks, and CIDR Notation Step by Step

Every IPv4 address has two halves:
- The **network part** (like a street name — which LAN the device belongs to).
- The **host part** (like a house number — which device on that LAN).

How do you know where the network part ends and the host part begins? From the **subnet mask** — or its modern shorthand, **CIDR notation** (`/24`, `/26`, `/16`). A `/26` prefix means the **first 26 bits** are the network part, leaving `32 - 26 = 6` host bits!

With `h` host bits, a subnet contains `2^h` total addresses — and you always subtract **2** for usable device addresses:
- The **first address** (all host bits `0`) is the **network address** (identifies the subnet itself).
- The **last address** (all host bits `1`) is the **broadcast address** (reaches every host in that subnet).

So for `192.168.10.0/26` (`h = 6`):
- Mask: 26 ones + 6 zeros = `255.255.255.192`.
- Total addresses: `2^6 = 64` (`.0` through `.63`).
- Network: `192.168.10.0`, Broadcast: `192.168.10.63`, Usable hosts: `64 - 2 = 62` (`.1` through `.62`).

## Worked Example: Computing Subnet Details Digit by Digit

```python
import ipaddress

net = ipaddress.IPv4Network("192.168.10.0/26")
usable = net.num_addresses - 2
print(f"network={net.network_address} mask={net.netmask}")
print(f"broadcast={net.broadcast_address} usable={usable}")
print("contains .50?", ipaddress.IPv4Address("192.168.10.50") in net)
print("contains .70?", ipaddress.IPv4Address("192.168.10.70") in net)
```

**Exact output:**
```text
network=192.168.10.0 mask=255.255.255.192
broadcast=192.168.10.63 usable=62
contains .50? True
contains .70? False
```

**Trace:**
1. `/26` leaves 6 host bits, giving `64` addresses from `.0` to `.63` and mask `255.255.255.192`.
2. `.50` lies inside `.0..63` (`True`), while `.70` belongs to the next `/26` block `.64..127` (`False`).

<!-- page -->

## Forgetting to Subtract 2 Usable Addresses

> **Watch out:** Never assign the **network address** (`.0`) or **broadcast address** (`.63`) to a real computer! Forgetting to subtract 2 from `2^h` is a classic beginner subnetting mistake: a `/24` has `256` total addresses but only **`254`** usable hosts; a `/30` (used for point-to-point router links) has `4` total addresses and only **`2`** usable hosts.

<!-- page -->

## Key Points

- **CIDR `/n`** means the first `n` bits are the network prefix and `32 - n` bits are host addresses.
- Usable hosts in a standard subnet = `2^(32 - n) - 2` (reserving the network and broadcast addresses).
- Two devices are on the same LAN only if their IP addresses fall inside the same subnet.
