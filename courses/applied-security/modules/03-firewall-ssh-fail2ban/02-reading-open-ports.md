# Reading Open Ports

## Explain

Before trusting a firewall, look at what is actually listening. On Linux, `ss -tlnp` lists TCP listening sockets: `-t` TCP, `-l` listening only, `-n` numeric addresses, `-p` the owning process. The column that matters most is **Local Address:Port**.

The address tells you who can reach the service. `127.0.0.1:8000` means loopback only — reachable from the machine itself, invisible outside. `0.0.0.0:8000` means **all IPv4 interfaces**, so anyone who can route to the machine can try that port; `[::]:8000` is the IPv6 equivalent. A specific address like `192.168.1.10:8000` binds one interface, such as the hospital LAN.

The classic accident: you start a quick Python file server to share a form or a report — `python3 -m http.server 8000` — and it binds `0.0.0.0` by default. On a VPS that publishes the whole folder to the internet, no password, directory listing included. Reading `ss` output turns that invisible accident into a visible line you can act on.

<!-- page -->

## Example

```python
lines = [
    "tcp LISTEN 0 4096 127.0.0.1:5432 0.0.0.0:*",
    "tcp LISTEN 0 4096 0.0.0.0:8000 0.0.0.0:*",
]
for line in lines:
    local = line.split()[4]
    addr, port = local.rsplit(":", 1)
    scope = "loopback" if addr == "127.0.0.1" else "ALL INTERFACES"
    print(port, addr, scope)
```

Output:

```text
5432 127.0.0.1 loopback
8000 0.0.0.0 ALL INTERFACES
```

<!-- page -->

## Trace

Each `ss` line is split into fields; field 4 (zero-based) is the local address. `rsplit(":", 1)` cuts at the **last** colon, separating address from port — important for IPv6 addresses full of colons. The database on 5432 is loopback-only: safe from the network. The file server on 8000 listens on all interfaces: on your VPS, that folder is public until you stop it or bind it with `--bind 127.0.0.1`.

## Watch out

- **`ss` without `-p`** hides which process owns the port; add `sudo` if process names are blank.
- **UDP is separate:** `ss -tlnp` shows TCP only. Use `ss -ulnp` for UDP services like DNS or WireGuard.
- **Firewall closed ≠ service safe:** if the firewall rule is later deleted or the machine moves networks, an all-interfaces bind is exposed again. Fix the bind, not just the wall.
- **Unknown process listening** is a finding, not a curiosity — identify it before assuming it is harmless.

<!-- page -->

## Key Points

- `ss -tlnp` is the ground truth of what listens; read the Local Address column first.
- `127.0.0.1` = this machine only; `0.0.0.0` / `[::]` = everyone who can reach it.
- Quick file servers bind all interfaces by default — bind loopback explicitly.
- Check UDP too, and always identify the owning process.
