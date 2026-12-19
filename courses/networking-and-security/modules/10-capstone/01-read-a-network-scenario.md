# Capstone Part 1: Reading a Hospital & VPS Topology

In this 3-part capstone, you audit a realistic small hospital + cloud VPS setup offline using pure Python:
- **Subnets:** Staff LAN (`10.10.0.0/24`), Guest Wi-Fi (`10.30.0.0/24`), Clinical IoT (`10.20.0.0/24`).
- **Cloud VPS (`203.0.113.20`):** serves HTTPS (`443`) to staff and patients, with PostgreSQL (`5432`) and SSH (`22`).

Part 1 inspects a topology dict to spot **overlapping subnets** and **publicly exposed internal ports**!

<!-- page -->

## Complete Worked Example: Detecting Overlapping Subnets

```python
import ipaddress

subnets = {"staff": "10.10.0.0/24", "lab": "10.10.0.128/25", "guest": "10.30.0.0/24"}
overlaps = []
names = sorted(subnets)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        if ipaddress.IPv4Network(subnets[names[i]]).overlaps(ipaddress.IPv4Network(subnets[names[j]])):
            overlaps.append((names[i], names[j]))
print("Overlapping pairs:", overlaps)  # [('lab', 'staff')]
```

<!-- page -->

## Flat-Network Oversight Trap

**Watch out:**
- **Overlapping subnets break routing silently:** If `lab` (`10.10.0.128/25`) sits inside `staff` (`10.10.0.0/24`), devices get duplicate IPs and packets route to the wrong interface. Always verify every pair of subnets with `.overlaps(...)`!

## Key Points
- Audit a topology by checking subnet non-overlap (`IPv4Network.overlaps`) and public port exposure.
- Separate Guest, Staff, Clinical IoT, and VPS management planes cleanly.
