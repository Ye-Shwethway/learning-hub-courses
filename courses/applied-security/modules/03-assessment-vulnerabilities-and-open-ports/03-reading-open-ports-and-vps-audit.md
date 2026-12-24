# Case Study: Reading Open Ports (`ss`/`netstat`) on Your VPS

*(Applied Case Study — tied to Security+ Ch 5: Vulnerability Scanning & Surface Audit)*

The single fastest audit you can run on either of your two Linux VPS servers is:
```text
sudo ss -tulnp
```
(`-t` TCP, `-u` UDP, `-l` listening, `-n` numeric ports, `-p` owning process).

Every row tells you **who is listening** and **where**:
- **`127.0.0.1:5432` or `[::1]:8080`:** bound strictly to **loopback** — ONLY programs on that same VPS can connect! Safe for databases and internal bot APIs.
- **`0.0.0.0:443` or `[::]:443`:** bound to **all interfaces** — reachable from the public internet (unless blocked by UFW/cloud firewall). Only intentional public front-doors (like HTTPS 443 or SSH 22) should ever appear here!

## Worked Example: Auditing `ss -tulnp` Output Against an Allowlist

```python
ss_lines = [
    "tcp LISTEN 0 128 0.0.0.0:22 0.0.0.0:* users:((\"sshd\",pid=801))",
    "tcp LISTEN 0 128 0.0.0.0:443 0.0.0.0:* users:((\"nginx\",pid=902))",
    "tcp LISTEN 0 128 127.0.0.1:5432 0.0.0.0:* users:((\"postgres\",pid=1003))",
    "tcp LISTEN 0 128 0.0.0.0:6379 0.0.0.0:* users:((\"redis-server\",pid=1104))",
]

allowed_public = {22, 443}
unexpected = []
for line in ss_lines:
    parts = line.split()
    local_addr = parts[4]
    host, port_str = local_addr.rsplit(":", 1)
    port = int(port_str)
    if host in ("0.0.0.0", "[::]", "*") and port not in allowed_public:
        unexpected.append((local_addr, parts[-1]))

print("unexpected public listeners:", unexpected)
```

**Exact output:**
```text
unexpected public listeners: [('0.0.0.0:6379', 'users:(("redis-server",pid=1104))')]
```

**Trace:**
1. `0.0.0.0:22` and `0.0.0.0:443` are in `allowed_public` -> OK.
2. `127.0.0.1:5432` is bound to loopback -> safe, skipped.
3. `0.0.0.0:6379` (Redis!) is exposed on all interfaces and NOT in `allowed_public` -> immediately flagged!

<!-- page -->

## Docker Silently Bypasses UFW When You Publish `-p 5432:5432`

> **Watch out:** On Linux, `docker run -p 5432:5432 postgres` binds to **`0.0.0.0:5432`** by default AND inserts its own `iptables` rule that **bypasses UFW**! Always bind internal containers explicitly to loopback: **`-p 127.0.0.1:5432:5432`**, and verify with `ss -tulnp` afterwards!

<!-- page -->

## Key Points

- `sudo ss -tulnp` is your 5-second truth check for every listening service on a Linux VPS.
- `127.0.0.1` / `[::1]` = local-only; `0.0.0.0` / `[::]` = every interface (public unless firewalled).
- Always diff your live `ss -tulnp` public listeners against a tiny explicit allowlist (e.g., `{22, 443}`).
