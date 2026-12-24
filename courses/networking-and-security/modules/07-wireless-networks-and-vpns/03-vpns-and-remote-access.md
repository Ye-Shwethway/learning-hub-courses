# Virtual Private Networks (VPNs) and Remote Access

Suppose you are traveling at a hotel and need to reach an internal server inside your hospital LAN without exposing that server to the whole public internet. A **VPN (Virtual Private Network)** solves this by wrapping your packets inside an **encrypted tunnel** across the public internet.

Two main VPN shapes:
- **Client-to-Site (Remote Access) VPN:** your laptop or phone connects to a VPN server (such as WireGuard or OpenVPN) at your office or cloud VPS and receives a private virtual IP on that internal network.
- **Site-to-Site VPN:** two routers (e.g., Main Hospital and Branch Clinic) maintain an always-on encrypted tunnel linking both LANs together.

VPN routing comes in two flavors:
- **Full tunnel:** *all* of your internet traffic routes through the VPN (great on untrusted hotel Wi-Fi).
- **Split tunnel:** only traffic bound for internal private subnets (`10.8.0.0/24`) goes through the VPN; regular browsing goes directly to the internet.

## Worked Example: Split-Tunnel vs Full-Tunnel VPN Routing

```python
import ipaddress

def vpn_route(dst_ip: str, internal_cidrs: list[str], full_tunnel: bool) -> str:
    if full_tunnel:
        return "via-vpn"
    addr = ipaddress.IPv4Address(dst_ip)
    for cidr in internal_cidrs:
        if addr in ipaddress.IPv4Network(cidr):
            return "via-vpn"
    return "direct-internet"

print("split -> internal:", vpn_route("10.8.0.5", ["10.8.0.0/24"], full_tunnel=False))
print("split -> public:  ", vpn_route("1.1.1.1", ["10.8.0.0/24"], full_tunnel=False))
print("full  -> public:  ", vpn_route("1.1.1.1", ["10.8.0.0/24"], full_tunnel=True))
```

**Exact output:**
```text
split -> internal: via-vpn
split -> public:   direct-internet
full  -> public:   via-vpn
```

**Trace:**
1. In split-tunnel mode, `10.8.0.5` matches the internal subnet and goes `via-vpn`, while `1.1.1.1` goes `direct-internet`.
2. In full-tunnel mode, *every* destination — including `1.1.1.1` — is encrypted through `via-vpn`.

<!-- page -->

## VPNs Are Not Magic Invisibility Cloaks

> **Watch out:** Commercial "privacy VPN" ads often claim a VPN makes you completely anonymous and immune to malware. False! A VPN encrypts traffic between your device and the VPN exit server — it does **not** stop phishing, malware downloads, browser cookies, or logging into your own account. Its true superpower is securely bridging you into private networks and protecting you on untrusted public Wi-Fi.

<!-- page -->

## Key Points

- A **VPN** creates an encrypted tunnel over the public internet for **client-to-site** (remote worker) or **site-to-site** (branch office) access.
- **Full tunnel** routes all traffic through the VPN; **split tunnel** routes only internal private subnets through the VPN.
- A VPN protects data in transit and lets you keep internal services off the public internet — it does not replace malware protection or safe browsing.
