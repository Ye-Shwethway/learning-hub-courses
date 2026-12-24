# Secure Network Design, Segmentation, and Firewalls

## Network Segmentation and Zones

Putting every device — guest phones, clinic reception PCs, medical devices, and servers — on one flat network means a single infected guest phone can scan every server. **Network segmentation** splits the network into isolated **zones** (often using **VLANs** — Virtual LANs):
- **Guest Wi-Fi zone:** internet access only; blocked from reaching internal LAN devices.
- **Staff LAN zone:** workstations and printers.
- **Screened subnet (DMZ):** public-facing servers isolated so a compromise there cannot walk straight into the internal database.

## Firewalls, IDS, and IPS

- **Firewall:** enforces allow/deny rules on network traffic. Modern **stateful firewalls** track active connections so replies to your outbound requests are allowed back in automatically, while unsolicited inbound traffic is **denied by default**.
- **IDS (Intrusion Detection System):** watches copies of traffic and raises alerts when it sees suspicious patterns (detective control).
- **IPS (Intrusion Prevention System):** sits inline and actively drops malicious traffic (preventive control).

<!-- page -->

## Worked Example: Evaluating a Default-Deny Firewall Rule Table

Firewalls evaluate rules **top to bottom** and stop at the **first matching rule**. If nothing matches, the implicit **default deny** at the bottom drops the packet. Let's simulate that exact evaluation order.

```python
RULES = [
    {"action": "ALLOW", "src_zone": "guest", "dst_zone": "internet", "port": 443},
    {"action": "DENY",  "src_zone": "guest", "dst_zone": "internal", "port": "*"},
    {"action": "ALLOW", "src_zone": "staff", "dst_zone": "internal", "port": 443},
]

def evaluate_packet(src_zone: str, dst_zone: str, port: int, rules: list[dict]) -> str:
    for r in rules:
        if r["src_zone"] == src_zone and r["dst_zone"] == dst_zone:
            if r["port"] == "*" or r["port"] == port:
                return r["action"]
    return "DENY"  # implicit default deny

print("guest->web:", evaluate_packet("guest", "internet", 443, RULES))
print("guest->lan:", evaluate_packet("guest", "internal", 443, RULES))
print("staff->lan_ssh:", evaluate_packet("staff", "internal", 22, RULES))
```

Output:
```text
guest->web: ALLOW
guest->lan: DENY
staff->lan_ssh: DENY
```

**Trace:** `guest -> internet:443` matches rule 1 (`ALLOW`). `guest -> internal:443` matches rule 2 (`DENY` on `*`). `staff -> internal:22` matches no rule, so it falls through to the implicit `DENY` at the bottom.

<!-- page -->

## Rule Ordering Matters

Watch out: **Putting a broad `ALLOW` rule above a specific `DENY` rule makes the `DENY` rule dead code.** Because firewalls stop at the first match, specific blocks must always appear above broader allows — and default-deny at the bottom means you only ever write explicit `ALLOW` rules for what you truly need.

## Key Points
- **Segmentation (VLANs / zones)** isolates guest Wi-Fi, staff PCs, and public servers to stop lateral movement.
- Firewalls evaluate rules **top to bottom** (first match wins) and end with **implicit default deny**.
- **IDS** detects and alerts; **IPS** sits inline and blocks.
- Keep guest networks strictly blocked from internal LAN subnets.