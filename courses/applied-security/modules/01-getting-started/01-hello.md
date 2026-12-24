# Your Systems, Your Attack Surface

## Explain: you cannot defend what you have not listed

Your **attack surface** is everything an attacker can reach, log into, or trick: every listening port, login page, bot command, API key, and account. Applied security starts with an **inventory** — a written list of what you run, where it runs, who can reach it, and what it can reach in turn. For you that list is concrete: two VPS hosts, the Orison Bot and its local Bot API, the staff web-fill forms, the hospital PC with its SSH tunnel, the laptop, and the cloud accounts (Google, GitHub, Telegram, MEXC) that tie them together.

An **exposure map** adds one question per item: *reachable from where?* A service bound to `127.0.0.1` is reachable only from its own machine. A service bound to `0.0.0.0` is reachable from the whole internet. That single difference decides whether a bug is a local nuisance or a public door.

<!-- page -->

## Example: scoring exposure in Python

```python
services = [
    {"name": "ssh", "bind": "0.0.0.0", "auth": "key"},
    {"name": "bot-api", "bind": "127.0.0.1", "auth": "token"},
    {"name": "web-form", "bind": "0.0.0.0", "auth": "none"},
]

def exposure(services):
    score = 0
    for s in services:
        if s["bind"] == "0.0.0.0":
            score += 2 if s["auth"] == "none" else 1
    return score

print(exposure(services))  # 3
```

## Trace

The loop visits `ssh` first: it listens on all interfaces, but key authentication protects it, so it adds 1. Next, `bot-api` is loopback-only, so the `if` is false and it adds nothing — the internet cannot even knock. Finally `web-form` is public with no authentication, the worst combination, adding 2. Total: 3. Notice the score is a *triage tool*, not truth: it tells you where to look first (the unauthenticated public form), not that a score of 3 is "safe".

<!-- page -->

## Explain: trust paths matter as much as ports

Inventory the **paths between** systems too. The hospital PC tunnel means the VPS is a stepping stone to a hospital desktop. A bot token means whoever holds it speaks as the bot in staff groups. A Google account that can reset other accounts is a master key. Attackers chain small footholds: one leaked token, then a trusted group, then a staff member who trusts the message.

Watch out: "it is only a small bot / only a form" is the classic blind spot. Small systems often hold big trust — staff act on bot messages precisely because they look official. Rate each inventory item by *what it can do if taken over*, not by how important it feels.

Also record **owners and recovery**: who can reset this, from where, and how would you notice? An item with no owner and no logging is invisible until it is abused.

<!-- page -->

## Key Points

- Attack surface = everything reachable or trickable: ports, logins, bots, forms, keys, accounts.
- Inventory first: what runs where, reachable from where, and what it can reach in turn.
- Loopback (`127.0.0.1`) vs all interfaces (`0.0.0.0`) is the first exposure question.
- Rate items by damage if taken over — small systems can hold big trust.
- Every item needs an owner, a recovery path, and a way to notice abuse.
