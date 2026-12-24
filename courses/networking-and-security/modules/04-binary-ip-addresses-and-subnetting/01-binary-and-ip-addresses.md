# Binary Numbers and IPv4 / IPv6 Addresses

Before reading an IP address, you need one quick math tool: **binary**. Computers store numbers as **bits** (`0` or `1`). Eight bits make one **byte** (also called an **octet**). Each bit position represents a power of 2 from right to left: `128, 64, 32, 16, 8, 4, 2, 1`. So one octet holds any integer from `0` (`00000000`) to `255` (`11111111`).

An **IP address** (Internet Protocol address) is a logical network address that tells routers *where* a device lives across the internet (unlike a MAC address, which only works inside one LAN).
- **IPv4** uses **32 bits** (4 octets), written in dotted decimal like `192.168.10.25`. Because 32 bits only allow ~4.3 billion addresses, the world ran out of public IPv4 addresses.
- **IPv6** uses **128 bits** (written as 8 groups of 4 hex digits, like `2001:db8::1`), providing enough addresses for every device on Earth for centuries.

## Worked Example: Converting an IPv4 Address to Binary

```python
import ipaddress

ip = ipaddress.IPv4Address("192.168.10.25")
octets = [int(x) for x in str(ip).split(".")]
bits = ".".join(f"{o:08b}" for o in octets)
print("decimal:", ip)
print("binary: ", bits)
print("v6 compressed:", ipaddress.IPv6Address("2001:0db8:0000:0000:0000:0000:0000:0001"))
```

**Exact output:**
```text
decimal: 192.168.10.25
binary:  11000000.10101000.00001010.00011001
v6 compressed: 2001:db8::1
```

**Trace:**
1. `192 = 128 + 64` -> `11000000`; `168 = 128 + 32 + 8` -> `10101000`; `10 = 8 + 2` -> `00001010`; `25 = 16 + 8 + 1` -> `00011001`.
2. Together they form the 32-bit IPv4 address `192.168.10.25`.
3. In IPv6, leading zeros in each group are dropped and one run of all-zero groups compresses to `::`, turning `2001:0db8:0000:...:0001` into `2001:db8::1`.

<!-- page -->

## An IP Address Is a Location, Not a Person

> **Watch out:** An **IP address is NOT a user identity!** A hospital Wi-Fi network shares one public IP among 50 staff phones, and a coffee-shop IP changes every time you walk out the door. Never use an IP address alone as proof of *who* a person is. Also remember every IPv4 octet must be `0..255` — `192.168.300.1` is always invalid!

<!-- page -->

## Key Points

- One byte (**octet**) = 8 bits = values `0` to `255` (`128, 64, 32, 16, 8, 4, 2, 1`).
- **IPv4** is 32 bits (4 decimal octets); **IPv6** is 128 bits (hex groups with `::` compression).
- An IP address identifies a network location, not a permanent person or device identity.
