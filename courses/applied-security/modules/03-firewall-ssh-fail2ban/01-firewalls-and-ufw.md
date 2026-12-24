# Firewalls and UFW

## Explain

A firewall decides which network traffic may reach a machine. The safe starting point is **default deny**: block every incoming connection unless a rule explicitly allows it. Then you open only the ports a real service needs — for your VPS, typically SSH (22) and the web ports (80/443) if a public site or reverse proxy runs there. Everything else stays shut, including services you forgot were running.

On Ubuntu, **UFW** (Uncomplicated Firewall) is the friendly front-end: `ufw default deny incoming`, `ufw allow 22/tcp`, `ufw enable`, and `ufw status numbered` to review. The numbered list matters because rules accumulate. A port opened for a one-week test — a temporary file server, a database console, a bot dashboard — often stays open for a year. Those **stale rules** are silent exposure: nobody attacks the door you watch; they try the door you forgot.

So firewall hygiene is a rhythm, not a one-time setup: list the rules, name the service behind each one, delete any rule whose service no longer exists, and re-check after every experiment.

<!-- page -->

## Example

```python
needed = {22, 80, 443}
rules = [22, 80, 443, 8000, 5432]
stale = [p for p in rules if p not in needed]
print("stale rules:", stale)
```

Output:

```text
stale rules: [8000, 5432]
```

<!-- page -->

## Trace

`needed` is the set of ports with a living purpose: SSH and the web. `rules` is what the firewall currently allows. The list comprehension walks each allowed port and keeps only those **not** in `needed`. Port 22 passes the test and is dropped from `stale`; 8000 (an old test server) and 5432 (a database that should never face the internet) are kept. The result is your deletion list: `ufw delete allow 8000`, then verify with `ufw status`.

## Watch out

- **Locking yourself out:** enable UFW before allowing SSH and your own session dies. Always `ufw allow 22/tcp` first, ideally from a second terminal.
- **"Allow from anywhere" by habit:** a rule can be limited to one source address, e.g. `ufw allow from 203.0.113.5 to any port 22`. Hospital admin access rarely needs the whole planet.
- **IPv6 forgotten:** UFW usually manages both, but a hand-written iptables rule may cover only IPv4, leaving the same port open on IPv6.
- **Deleting the rule but not the service:** closing the port hides the service; stopping the service removes the risk entirely. Do both.

<!-- page -->

## Key Points

- Default deny incoming; allow only ports with a named, living service.
- Review `ufw status numbered` regularly and delete stale rules from old experiments.
- Allow SSH before enabling the firewall, and restrict sensitive ports by source address where possible.
- A closed port plus a stopped service beats either one alone.
