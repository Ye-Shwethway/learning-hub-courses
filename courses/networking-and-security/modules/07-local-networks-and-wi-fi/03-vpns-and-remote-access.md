# VPNs and Safe Remote Access

Suppose you need to reach an internal hospital dashboard (`10.10.0.50`) or your VPS admin port from home. Instead of exposing internal services directly to the public internet, a **VPN** (such as WireGuard or Tailscale) wraps your IP packets inside an **encrypted UDP tunnel** to your trusted gateway:

- **Split-tunnel VPN:** only traffic for private prefixes (`10.10.0.0/16`) goes through the VPN tunnel; normal web browsing goes straight to your local ISP (fast and practical for remote hospital access!).
- **Full-tunnel VPN (`0.0.0.0/0`):** *all* traffic routes through the VPN gateway (useful on untrusted cafe Wi-Fi).

<!-- page -->

## Complete Worked Example: Split-Tunnel vs Full-Tunnel Routing

```python
import ipaddress

def vpn_route(dst_ip, allowed_ips):
    ip = ipaddress.IPv4Address(dst_ip)
    return "vpn_tunnel" if any(ip in ipaddress.IPv4Network(c) for c in allowed_ips) else "direct_isp"

print(vpn_route("10.10.0.50", ["10.10.0.0/16"]))  # vpn_tunnel
print(vpn_route("93.184.216.34", ["10.10.0.0/16"]))  # direct_isp
print(vpn_route("93.184.216.34", ["0.0.0.0/0"]))     # vpn_tunnel (full tunnel)
```

<!-- page -->

## VPN Misconception Trap

**Watch out:**
- **Assuming a commercial VPN makes you "anonymous" or stops phishing/malware:** A VPN encrypts traffic between your laptop and the VPN server — it simply shifts trust from your ISP to the VPN provider. It does **not** stop malicious downloads, phishing sites, or browser tracking cookies!

## Key Points
- A VPN creates an encrypted tunnel so remote devices can reach private LAN/VPS resources safely without exposing ports publicly.
- Split-tunnel routes only specified prefixes (`AllowedIPs`) over the tunnel; full-tunnel routes `0.0.0.0/0`.
