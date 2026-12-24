# Port Forwarding and Public Services

## Explain

**Port forwarding** on a router tells it: traffic arriving at this public port goes to that internal machine. It is the oldest way to publish a service — and the most dangerous, because it punches a permanent hole straight to a device that was designed for a trusted LAN. Forward to a hospital PC and every scanner on earth can probe whatever listens there: remote desktop, file sharing, an old web admin page. The router does not authenticate, rate-limit, or log meaningfully; it just delivers attackers to the door.

Sometimes public **is** intended: the staff forms must open from phones, the bot needs its webhook. Intended-public is a checklist, not a shrug. The service sits behind HTTPS, requires **authentication** before showing anything sensitive, **rate-limits** login attempts, runs patched software, and logs access. Prefer reaching that state through a reverse proxy or tunnel on a hardened host rather than a raw forward into the LAN.

The deciding question for every open port: *did I choose this exposure, and can I name its protections?* If either answer is no, close it.

<!-- page -->

## Example

```python
service = {"public": True, "auth": True, "rate_limit": False,
           "https": True}
missing = [k for k in ("auth", "rate_limit", "https")
           if not service[k]]
print("ready to publish:", service["public"] and not missing)
print("missing:", missing)
```

Output:

```text
ready to publish: False
missing: ['rate_limit']
```

<!-- page -->

## Trace

The dictionary records the service's protections. The comprehension collects every required protection that is absent — here only `rate_limit`. Because `missing` is non-empty, `ready to publish` is `False` even though the service is public, authenticated, and on HTTPS. One missing layer is enough to wait: without rate limiting, the login page invites unlimited password guessing.

## Watch out

- **UPnP forwards ports without asking you** — games and cameras request holes automatically. Disable UPnP on the hospital router and audit its forwarding table.
- **Forwarding to RDP (3389) or SMB (445)** is an invitation to ransomware crews; use a tunnel or VPN instead, always.
- **A forwarded port to a patched service today** is a forwarded port to an unpatched service next year. Public means a patching duty.
- **Dynamic DNS names** make your forwarded services easy to find and remember — for everyone.

<!-- page -->

## Key Points

- Router port forwarding delivers the internet to a LAN device with no protection of its own.
- Intended-public requires HTTPS + authentication + rate limiting + patching + logs, all of them.
- Prefer proxy/tunnel on a hardened host over raw forwards into the hospital LAN.
- Disable UPnP; never forward RDP or SMB; audit the forwarding table regularly.
