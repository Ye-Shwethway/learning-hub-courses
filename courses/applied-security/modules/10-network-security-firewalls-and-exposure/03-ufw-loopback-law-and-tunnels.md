# Case Study: UFW Firewall, the Loopback Law, and Safe Tunnels

> **Case-Study Addition** (tied to Security+ Ch 12 — Network Security): directly hardens your two VPS servers and staff forms server with UFW, the `127.0.0.1` loopback binding rule, and Cloudflare/SSH tunnels.

## UFW: Simple Default-Deny Firewall on Ubuntu

On Ubuntu/Debian VPS servers, **UFW** (Uncomplicated Firewall) sets a clean default-deny inbound policy in four commands:
```text
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp     # always allow SSH BEFORE enabling!
sudo ufw allow 443/tcp    # only if serving HTTPS directly
sudo ufw enable
```

## The Loopback Law (`127.0.0.1` vs `0.0.0.0`)

When a backend app (like your staff forms app on port 8000, a bot dashboard, or a database) starts up, it binds to an IP address:
- **`0.0.0.0:8000`** means "listen on EVERY network interface, including the public internet." Even worse, **Docker port publishing (`-p 8000:8000`) modifies `iptables` directly and can bypass UFW!**
- **`127.0.0.1:8000`** (the **loopback** address) means "accept connections ONLY from this same machine."

**The Loopback Law:** bind every internal app, admin panel, and database to `127.0.0.1` (and in Docker use `-p 127.0.0.1:8000:8000`), then expose only what needs public access through a reverse proxy (Nginx/Caddy with TLS) or a tunnel.

## Tunnels Without Opening Public Ports

- **Cloudflare Tunnel (`cloudflared`):** your VPS makes an *outbound* encrypted connection to Cloudflare, which forwards HTTPS traffic to `127.0.0.1:8000` — you need **zero** open inbound web ports on your VPS.
- **SSH local port forwarding (`ssh -L 8080:127.0.0.1:8080 admin@vps`):** lets you reach a private admin dashboard on your VPS from your own laptop browser without ever exposing that dashboard to the internet.

<!-- page -->

## Worked Example: Auditing `ss -tulpn` Listening Sockets

Running `ss -tulpn` on a Linux VPS lists every listening socket. Let's write an auditor that catches any internal service accidentally bound to `0.0.0.0` (or `::`) instead of `127.0.0.1`.

```python
PUBLIC_ALLOWED_PORTS = {22, 80, 443}

def audit_listeners(sockets: list[dict]) -> list[str]:
    exposed = []
    for s in sockets:
        if s["bind"] in ("0.0.0.0", "::", "*") and s["port"] not in PUBLIC_ALLOWED_PORTS:
            exposed.append(f"{s['service']}:{s['port']}")
    return sorted(exposed)

listeners = [
    {"service": "sshd", "bind": "0.0.0.0", "port": 22},
    {"service": "nginx", "bind": "0.0.0.0", "port": 443},
    {"service": "forms-app", "bind": "127.0.0.1", "port": 8000},
    {"service": "postgres", "bind": "0.0.0.0", "port": 5432},
    {"service": "bot-admin", "bind": "0.0.0.0", "port": 9090},
]

print("exposed_internal:", audit_listeners(listeners))
```

Output:
```text
exposed_internal: ['bot-admin:9090', 'postgres:5432']
```

**Trace:** `sshd` (22) and `nginx` (443) are intentionally public. `forms-app` is properly bound to `127.0.0.1:8000`. `postgres` (5432) and `bot-admin` (9090) are bound to `0.0.0.0` and flagged immediately.

<!-- page -->

## Watch Out for Docker + UFW

Watch out: **Running `docker run -p 8000:8000` exposes port 8000 to the entire internet even when `ufw status` says port 8000 is blocked.** Docker writes rules directly to `iptables` ahead of UFW. Always bind published container ports explicitly to loopback: `-p 127.0.0.1:8000:8000`.

## Key Points
- Enable **UFW** with `default deny incoming` — always `ufw allow 22/tcp` first so you don't lock yourself out.
- **Loopback Law:** bind internal apps, admin panels, databases, and Docker ports (`-p 127.0.0.1:8000:8000`) to `127.0.0.1`.
- Use **Cloudflare Tunnel** for zero-inbound-port web publishing and **SSH port forwarding (`ssh -L`)** for private admin tools.
- Check live bindings on your VPS with `ss -tulpn`.