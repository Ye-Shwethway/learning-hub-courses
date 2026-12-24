# Tunnels: Cloudflare and SSH

## Explain

Sometimes a service must be reachable but the machine cannot — or should not — accept incoming connections: the hospital PC behind a router, a bot webhook endpoint, a form server on a connection with no public address. A **tunnel** solves this by reversing the direction: the machine dials **out** to a relay, and traffic returns down that established connection. No inbound port opens, no router forwarding is needed, and the firewall's default-deny stays intact.

Two common forms: a **Cloudflare Tunnel** (`cloudflared`) gives a public hostname with TLS, good for staff-facing forms; an **SSH reverse tunnel** (`ssh -R`) forwards a port on your VPS back to a service on the local machine, good for private admin access. Both share one secret that guards everything: the tunnel **token** or SSH key. Whoever holds the token can publish services as you.

Token hygiene is therefore the lesson inside the lesson. A token pasted on the **command line** is visible to every user in the process list (`ps aux`) and often lands in shell history. A token in a **token file** with owner-only permissions (`chmod 600`), or an environment file outside the repo, stays private. Same secret, very different exposure.

<!-- page -->

## Example

```python
cmd = "cloudflared tunnel run --token eyJhbGciOi-secret-value"
parts = cmd.split()
safe = ["***" if parts[i-1] == "--token" else p
        for i, p in enumerate(parts)]
print(" ".join(safe))
```

Output:

```text
cloudflared tunnel run --token ***
```

<!-- page -->

## Trace

The command is split into words. The comprehension keeps each word, except the one immediately **after** `--token`, which it replaces with `***`. That redacted line is safe to paste into a log, a chat, or a support message. The original is not: anyone seeing it owns your tunnel. Prefer `--token-file` so the secret never appears in a command at all, and rotate the token if it ever did.

## Watch out

- **Tokens in git history are public forever** — even after deletion, clones keep them. Rotate first, then clean.
- **A tunnel bypasses your firewall by design.** Whatever you point it at becomes reachable; point it at the proxy or the one intended service, never at a whole machine's admin ports.
- **SSH tunnels need keepalives** (`ServerAliveInterval`) or they die silently and staff see a dead form.
- **Name tunnels per machine** so revoking one hospital PC does not kill every service.

<!-- page -->

## Key Points

- Tunnels dial out; no inbound port, no port forwarding, default-deny intact.
- Cloudflare Tunnel for public hostnames, SSH reverse tunnel for private admin paths.
- The token is the keys to the tunnel: token file with `chmod 600`, never the command line.
- A leaked token means rotate immediately — redaction after the fact is not enough.
