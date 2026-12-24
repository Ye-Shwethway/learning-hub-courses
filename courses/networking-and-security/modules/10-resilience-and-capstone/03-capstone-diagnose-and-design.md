# Capstone: Diagnose a Broken Network & Design a Safe LAN

You now have the full beginner-to-confident networking foundation from *Networking All-in-One For Dummies* and *CompTIA Network+*:
- **Physical & Local (M01–M03):** nodes, star topology, MAC addresses, switches, VLANs, routers, OSI & TCP/IP layers.
- **Addressing & Core Services (M04–M06):** binary, IPv4/IPv6, subnetting/CIDR, ports, NAT, routing tables, DHCP, DNS, TCP vs UDP, HTTP & HTTPS/TLS.
- **Wireless, Tools & Security (M07–M10):** Wi-Fi bands & WPA3, VPNs, `ipconfig`/`arp`/`ping`/`tracert`/`nslookup`, CIA triad, salted passwords + MFA, default-deny firewalls, 3-2-1 backups, and incident response.

Let's put it all together in one end-to-end **Clinic LAN Design & Security Audit**!

## Worked Example: End-to-End Clinic Network Plan Checker

```python
import ipaddress

def audit_clinic_plan(plan: dict) -> list[str]:
    issues = []
    staff = ipaddress.IPv4Network(plan["staff_cidr"])
    guest = ipaddress.IPv4Network(plan["guest_cidr"])
    if staff.overlaps(guest):
        issues.append("staff and guest subnets overlap")
    if plan["wifi_mode"] not in ("WPA2-AES", "WPA3"):
        issues.append("weak Wi-Fi encryption")
    if plan["default_inbound"] != "DENY":
        issues.append("firewall is not default-deny inbound")
    if not plan["has_offsite_backup"]:
        issues.append("missing offsite backup")
    return issues

good = {
    "staff_cidr": "192.168.10.0/24",
    "guest_cidr": "192.168.20.0/24",
    "wifi_mode": "WPA3",
    "default_inbound": "DENY",
    "has_offsite_backup": True,
}
print("audit issues:", audit_clinic_plan(good))
```

**Exact output:**
```text
audit issues: []
```

**Trace:**
1. `staff.overlaps(guest)` verifies the two VLAN subnets (`192.168.10.0/24` and `192.168.20.0/24`) do not collide.
2. Wi-Fi uses `WPA3`, firewall uses default-deny inbound, and an offsite backup exists -> `[]` (clean design!).

<!-- page -->

## Never Skip Documentation

> **Watch out:** Even a perfectly engineered LAN becomes unmaintainable if nobody writes down the subnet map, VLAN IDs, router IP, and backup schedule! Keep a simple one-page network map (without plaintext passwords!) so troubleshooting a 2 AM outage takes minutes instead of hours.

<!-- page -->

## Key Points

- A clean small-network design separates Staff and Guest onto non-overlapping VLAN subnets, secures Wi-Fi with WPA3, enforces default-deny inbound, and backs up with 3-2-1.
- You are now ready for Pack 2 (**Applied Security**), where you apply CompTIA Security+ directly to hardening your own Linux VPS servers, bots, forms, and accounts!
