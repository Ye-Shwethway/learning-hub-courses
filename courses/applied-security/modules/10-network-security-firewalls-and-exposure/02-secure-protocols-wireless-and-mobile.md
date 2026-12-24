# Secure Protocols, Wireless Security, and Mobile Devices

## Replace Cleartext Protocols with Encrypted Equivalents

Legacy protocols send passwords and data in readable **cleartext** across the network. Modern hardening replaces every cleartext protocol with its encrypted twin:
- **HTTP (80) → HTTPS (443)** (TLS)
- **Telnet (23) → SSH (22)**
- **FTP (21) → SFTP (22)** (over SSH)
- **Plain DNS (53) → DoH / DoT** (DNS over HTTPS / TLS) where privacy from local networks matters.

## Wireless and Mobile Security

Wi-Fi travels through walls, so wireless security protects the airwaves:
- **Avoid WEP and WPA (TKIP):** both are broken and cracked in minutes.
- **Use WPA2-AES or WPA3:** WPA3 is the current gold standard and resists offline dictionary attacks on the Wi-Fi passphrase.
- **Enterprise vs. Personal:** homes and small clinics use **WPA2/WPA3-Personal** (a shared strong passphrase — and a *separate* guest SSID); larger organizations use **WPA2/WPA3-Enterprise** (per-user login via a RADIUS server).
- **Mobile devices (phones/tablets):** enforce screen lock + biometrics, automatic OS updates, full-device encryption, and remote-wipe capability (via **MDM** — Mobile Device Management — or built-in Find My Device) in case a staff phone is lost.

<!-- page -->

## Worked Example: Auditing Services for Cleartext Protocols and Weak Wi-Fi

Let's write a small checker that maps insecure protocols to their secure replacements and flags weak Wi-Fi encryption modes.

```python
SECURE_REPLACEMENT = {
    "http": "https",
    "telnet": "ssh",
    "ftp": "sftp",
}

WEAK_WIFI = {"open", "wep", "wpa-tkip"}

def audit_protocols(services: list[str]) -> dict[str, str]:
    return {s: SECURE_REPLACEMENT[s] for s in services if s in SECURE_REPLACEMENT}

def audit_wifi(ssids: list[dict]) -> list[str]:
    return sorted(w["ssid"] for w in ssids if w["security"].lower() in WEAK_WIFI)

print("replace:", audit_protocols(["https", "ftp", "telnet", "ssh"]))
print("weak_wifi:", audit_wifi([
    {"ssid": "Clinic-Staff", "security": "WPA3"},
    {"ssid": "Old-Printer-Net", "security": "WEP"},
]))
```

Output:
```text
replace: {'ftp': 'sftp', 'telnet': 'ssh'}
weak_wifi: ['Old-Printer-Net']
```

**Trace:** `https` and `ssh` are already encrypted so they are skipped; `ftp` and `telnet` are flagged with their encrypted replacements (`sftp`, `ssh`). For Wi-Fi, `Clinic-Staff` uses `WPA3` (good), while `Old-Printer-Net` uses broken `WEP` and is flagged.

<!-- page -->

## Watch Out for Evil Twins and Router Admin Passwords

Watch out: **The Wi-Fi password and the router admin password are two different secrets.** If you leave the router's web admin page on its factory default password (`admin/admin`), any guest or staff member who connects to the Wi-Fi can log into the router, change DNS servers, or open ports. Also warn staff not to connect to open look-alike Wi-Fi hotspots (**evil twins**) at cafes without HTTPS/VPN.

## Key Points
- Replace **Telnet → SSH**, **FTP → SFTP**, and **HTTP → HTTPS** everywhere.
- Use **WPA3** (or **WPA2-AES**) for Wi-Fi; retire WEP and WPA-TKIP; always change the router's default admin password.
- Protect mobile devices with strong lock screens, encryption, updates, and remote-wipe capability.