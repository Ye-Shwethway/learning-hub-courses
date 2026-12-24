# A Step-by-Step Method for Solving Network Problems

Both *Networking For Dummies* and *CompTIA Network+* teach the same disciplined 7-step **troubleshooting methodology** so you fix problems methodically instead of randomly changing settings:
1. **Identify the problem:** ask what changed, and check scope (one PC or the whole floor?).
2. **Establish a theory of probable cause:** start from Layer 1 up (*bottom-up*: cable/Wi-Fi -> IP/DHCP -> Gateway -> DNS -> Application).
3. **Test the theory:** run one targeted check (`ipconfig`, `ping`, `nslookup`).
4. **Establish a plan of action:** decide the fix and consider any side effects.
5. **Implement the solution:** change **one thing at a time**.
6. **Verify full system functionality:** confirm the user's actual task works end-to-end.
7. **Document findings:** write down the root cause and fix so next time takes 2 minutes instead of 2 hours!

## Worked Example: Bottom-Up Diagnostic Decision Tree

```python
def diagnose(link_up: bool, has_valid_ip: bool, ping_gw: bool, ping_public_ip: bool, dns_ok: bool) -> str:
    if not link_up:
        return "L1: check cable or Wi-Fi connection"
    if not has_valid_ip:
        return "L3/DHCP: check DHCP server or static IP"
    if not ping_gw:
        return "L2/L3: check gateway IP, switch port, or VLAN"
    if not ping_public_ip:
        return "WAN/Router: check ISP modem, NAT, or firewall"
    if not dns_ok:
        return "DNS: check DNS server settings"
    return "Network healthy: check target service or application"

print(diagnose(True, True, True, True, False))
print(diagnose(True, False, False, False, False))
```

**Exact output:**
```text
DNS: check DNS server settings
L3/DHCP: check DHCP server or static IP
```

**Trace:**
1. First case passes link, IP, gateway, and public IP, failing only at `dns_ok` -> immediately isolates a DNS settings issue.
2. Second case has link up but no valid IP (e.g., APIPA) -> stops at `L3/DHCP` without wasting time debugging DNS or the ISP!

<!-- page -->

## Change One Thing at a Time

> **Watch out:** Changing three settings at once (rebooting the router, editing DNS, and swapping the cable before testing) makes it impossible to know what actually fixed — or broke! — the network. Test after **each** single change, and always check Layer 1 (physical link / Wi-Fi) before diving into complex firewall rules!

<!-- page -->

## Key Points

- Follow the 7-step troubleshooting method: Identify -> Hypothesize -> Test -> Plan -> Fix -> Verify -> Document.
- Use **bottom-up** isolation: Physical link -> IP/DHCP -> Default gateway -> Public IP -> DNS -> Application.
- Always determine scope first (one device vs whole building) and change one variable at a time.
