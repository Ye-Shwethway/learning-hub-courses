# Securing Wi-Fi (WPA2/WPA3) and Small-Network Shapes

Because Wi-Fi radio waves pass right through walls into the parking lot, **wireless encryption** is mandatory:
- **WEP / WPA (old):** completely broken — never use.
- **WPA2-AES (CCMP):** solid baseline supported by almost every device.
- **WPA3:** modern standard with stronger password handshake protection (SAE) against offline cracking.

When planning a real home or small hospital LAN, **network segmentation** is your best friend. Instead of putting every device on one flat subnet:
- **Staff / Internal VLAN:** hospital workstations and printers.
- **Guest Wi-Fi VLAN:** patients and visitors — internet access ONLY, blocked from reaching the Staff VLAN or the router's admin page!
- **IoT / Cameras VLAN:** isolated from staff computers.

## Worked Example: Auditing a Small Hospital Wi-Fi & Router Configuration

```python
def audit_wifi_config(cfg: dict) -> list[str]:
    issues = []
    if cfg["encryption"] not in ("WPA2-AES", "WPA3"):
        issues.append("weak Wi-Fi encryption")
    if cfg["admin_password"] == cfg["wifi_password"]:
        issues.append("router admin password matches Wi-Fi password")
    if cfg["guest_can_reach_lan"]:
        issues.append("guest Wi-Fi is not isolated from staff LAN")
    return issues

sample = {
    "encryption": "WPA2-AES",
    "wifi_password": "HospitalGuest2026!",
    "admin_password": "HospitalGuest2026!",
    "guest_can_reach_lan": True,
}
print(audit_wifi_config(sample))
```

**Exact output:**
```text
['router admin password matches Wi-Fi password', 'guest Wi-Fi is not isolated from staff LAN']
```

**Trace:**
1. Encryption is `WPA2-AES` (passes).
2. `admin_password == wifi_password` is flagged immediately: anyone given the Wi-Fi password could log into the router admin panel!
3. `guest_can_reach_lan` is `True` -> flagged because visitors should never be able to scan staff PCs.

<!-- page -->

## Two Completely Different Passwords!

> **Watch out:** **The Wi-Fi password and the router admin password are two completely different secrets!** You hand the Wi-Fi password to staff and visitors; if you leave the router admin password at the factory default (`admin`/`admin`) or reuse the Wi-Fi password, anyone on Wi-Fi can hijack your router's DNS settings! Also never rely on "hiding the SSID" for security — Wi-Fi scanners still see hidden networks in seconds.

<!-- page -->

## Key Points

- Use **WPA3** (or **WPA2-AES**); never use WEP or open unencrypted Wi-Fi for internal networks.
- Separate **Staff**, **Guest**, and **IoT** onto isolated VLANs so visitors only get internet access.
- Always change the **router admin password** to a strong, unique secret separate from the Wi-Fi password.
