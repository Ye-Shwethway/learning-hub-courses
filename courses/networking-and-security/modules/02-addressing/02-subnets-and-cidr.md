# Subnets and CIDR Notation

**CIDR notation** (`192.168.10.0/26`) splits a 32-bit IPv4 address into two parts:
- The first **`/prefix`** bits (`26` bits) identify the **network**.
- The remaining **`32 - prefix`** bits (`6` bits) identify **hosts** inside that subnet.

Every standard subnet reserves **2** addresses: the very first (**network address**) and the very last (**broadcast address**), leaving **`2^(32 - prefix) - 2`** usable host addresses (for `/prefix <= 30`).

<!-- page -->

## Complete Digit-by-Digit Worked Calculation: `192.168.10.0/26`

1. **Host bits:** `32 - 26 = 6` bits.
2. **Subnet mask:** `26` ones + `6` zeros = `11111111.11111111.11111111.11000000` = **`255.255.255.192`**.
3. **Total addresses:** `2^6 = 64` (`0..63`).
4. **Network address:** `192.168.10.0` (all host bits `0`).
5. **Broadcast address:** `192.168.10.63` (all host bits `1`).
6. **Usable host range:** **`192.168.10.1`** through **`192.168.10.62`** (`64 - 2 = 62` usable hosts).

```python
import ipaddress

net = ipaddress.ip_network("192.168.10.0/26")
print("netmask:", net.netmask)            # 255.255.255.192
print("network:", net.network_address)    # 192.168.10.0
print("broadcast:", net.broadcast_address)# 192.168.10.63
print("usable:", net.num_addresses - 2)   # 62
print("contains .50?", ipaddress.ip_address("192.168.10.50") in net)  # True
print("contains .70?", ipaddress.ip_address("192.168.10.70") in net)  # False
```

<!-- page -->

## Non-Zero Host Bits Trap

**Watch out:**
- **Passing a host IP with `strict=True` to `ip_network`:** `ipaddress.ip_network("192.168.10.50/26")` raises `ValueError: has host bits set` because `.50` is not the `.0` network boundary! Pass `strict=False` when normalizing a device's interface IP to find its subnet.

## Key Points
- `/prefix` fixes the first `prefix` bits; `32 - prefix` host bits give `2^(32 - prefix) - 2` usable hosts.
- First address = network; last address = broadcast; everything between = usable hosts.
- Use `ipaddress.ip_network(..., strict=False)` to compute subnet boundaries reliably.
