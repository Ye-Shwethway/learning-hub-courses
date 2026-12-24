# The Loopback Law

## Explain

Here is a law worth taping above every server you run: **bind to loopback by default**. A service listening on `127.0.0.1` can only be reached from the same machine. Databases, bot admin panels, form backends, dashboards — almost everything you run has no business being directly reachable from the network, so loopback is its correct home.

When something genuinely must be public, do not move the service; put a **reverse proxy** in front of it. Nginx or Caddy listens on 443, terminates TLS, and forwards requests to `127.0.0.1:8000`. The public sees one hardened door with certificates, request limits, and access logs; the application behind it stays unreachable except through that door. Your staff forms work exactly this way: the form service binds loopback, the proxy is the only public face.

The law also protects you from your own future mistakes. A firewall rule deleted in a hurry, a VPS migrated to a new network — if the bind is loopback, none of it exposes the service.

<!-- page -->

## Example

```python
services = {"forms": "127.0.0.1", "database": "127.0.0.1",
            "dashboard": "0.0.0.0"}
for name, bind in services.items():
    verdict = "ok" if bind == "127.0.0.1" else "EXPOSED - fix bind"
    print(name, bind, verdict)
```

Output:

```text
forms 127.0.0.1 ok
database 127.0.0.1 ok
dashboard 0.0.0.0 EXPOSED - fix bind
```

<!-- page -->

## Trace

The dictionary maps each service to its bind address. The loop checks one question per service: is this loopback? Forms and database pass. The dashboard binds all interfaces, so anyone who can reach the VPS can try its login page — the fix is to rebind it to `127.0.0.1` and reach it through the proxy or an SSH tunnel instead. One comparison per service is the whole audit; run it after every deployment.

## Watch out

- **Framework defaults betray you:** many dev servers bind `0.0.0.0` when told `--host 0.0.0.0` for testing, and the flag survives into production. Check the actual bind with `ss`, not the intention.
- **`localhost` can resolve to `::1`** while your proxy forwards to `127.0.0.1` — a mismatch that looks like downtime. Be explicit with addresses.
- **Loopback is not authentication.** Any local process or compromised service can reach loopback ports; keep passwords on admin panels anyway.
- **Docker publishes ports on all interfaces** by default: `-p 8000:8000` is public; `-p 127.0.0.1:8000:8000` obeys the law.

<!-- page -->

## Key Points

- Default bind is `127.0.0.1`; public reachability must be a deliberate exception.
- A reverse proxy is the one public door; applications stay behind it on loopback.
- Verify real binds with `ss` after deploys — defaults and Docker flags expose silently.
- Loopback shrinks exposure; it does not replace authentication.
