# Attack Surfaces, Open Ports, and Defence in Depth

Your **attack surface** is every exposed entry point an attacker can touch: open TCP/UDP ports, web forms, SSH logins, and outdated software. Shrinking the attack surface (closing unused ports, disabling unneeded services) is the cheapest, highest-leverage defence you have.

**Defence in depth** stacks independent layers so no single failure is fatal:
1. Firewall closes everything except `443` (and SSH via VPN only).
2. SSH uses **key-based authentication** (password login disabled).
3. Application runs as a non-root user (**least privilege**).
4. Automated offline backups survive even total server compromise.

<!-- page -->

## Complete Worked Example: Auditing a VPS Firewall

```python
vps_rules = [
    {"port": 443, "source": "0.0.0.0/0", "service": "https"},
    {"port": 5432, "source": "0.0.0.0/0", "service": "postgres"},  # DANGER!
    {"port": 22, "source": "10.99.0.0/24", "service": "ssh-vpn"},  # restricted to VPN
]

risky = [r["service"] for r in vps_rules if r["source"] == "0.0.0.0/0" and r["port"] not in (80, 443)]
print("Risky public ports:", risky)  # ['postgres']
```

<!-- page -->

## Obscurity & "Just to Test" Traps

**Watch out:**
- **Opening a port "just to test" on a public VPS:** Automated botnets scan the entire IPv4 internet every few minutes! Opening PostgreSQL (`5432`), Redis (`6379`), or password-SSH (`22`) to `0.0.0.0/0` "for ten minutes while debugging" routinely gets machines brute-forced or compromised before you even finish testing!
- **Security through obscurity:** Moving SSH from port `22` to `2222` or hiding an admin page at `/secret-admin-99` without real authentication is **not** security — automated scanners find non-standard ports in seconds.

## Key Points
- Expose only strictly necessary ports (`443`) to `0.0.0.0/0`; put databases and admin tools behind `127.0.0.1` or a VPN.
- Stack independent defences (firewall + key auth + least privilege + backups).
- Obscurity (non-standard ports, secret URLs) is never a substitute for real authentication.
