# Home & Hospital Network Segmentation

Putting patient guest phones, staff laptops, printers, and medical monitors on one flat `192.168.1.0/24` subnet means a single infected guest phone can scan every clinical device!

**Network segmentation** separates trust zones into distinct subnets (or VLANs) with firewall rules between them:
- **Guest Wi-Fi (`10.30.0.0/24`):** internet access ONLY — blocked from reaching Staff LAN or Clinical devices.
- **Staff LAN (`10.10.0.0/24`):** reaches internal clinic apps and internet.
- **Clinical / IoT (`10.20.0.0/24`):** tightly restricted to only the specific server ports they need.

<!-- page -->

## Complete Worked Example: Zone-to-Zone Firewall Policy

```python
ALLOWED_FLOWS = {
    ("guest", "internet"),
    ("staff", "internet"),
    ("staff", "clinical_app"),
    ("clinical_iot", "clinical_app"),
}

def can_reach(src_zone, dst_zone):
    return (src_zone, dst_zone) in ALLOWED_FLOWS

print(can_reach("guest", "internet"))      # True
print(can_reach("guest", "clinical_iot"))  # False (isolated!)
```

<!-- page -->

## Wi-Fi Password vs Router Admin Password Trap

**Watch out:**
- **"The Wi-Fi password" vs "the router admin password" are TWO DIFFERENT SECRETS:**
  - The **Wi-Fi passphrase** lets a device join the wireless radio network.
  - The **router admin password** controls the router's management page (`http://192.168.1.1`).
  - If you change the Wi-Fi passphrase yet leave the router admin login at default `admin / admin`, anyone on your Wi-Fi (or a guest!) can log into the router, hijack DNS settings, or open ports! Always change BOTH to strong unique secrets and disable remote WAN admin.

## Key Points
- Segment Guest Wi-Fi, Staff LAN, and Clinical/IoT devices into separate subnets with default-deny rules between them.
- Wi-Fi passphrase and router admin password are two completely separate secrets — secure both.
