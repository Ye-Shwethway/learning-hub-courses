# Threat Actors, Attack Vectors, and Attack Surfaces

To defend realistically, you need to know *who* attacks systems and *how* they get in:
- **Threat actors:** **Opportunistic/automated bots & script kiddies** (scanning every public IP 24/7 — the #1 daily threat to personal VPS servers!), **organized cybercrime** (ransomware, credential theft, wire fraud), **insiders** (accidental mistakes or disgruntled staff), and **nation-state** actors.
- **Attack vector:** the specific path an attacker uses (phishing email, exposed SSH port with weak password, unpatched web form, poisoned software package, or a stolen API key).
- **Attack surface:** the sum of *every* exposed port, web endpoint, user account, shared link, and third-party integration an attacker could touch. Reducing your attack surface (turning off unused ports, removing unused accounts, binding internal apps to `127.0.0.1`) shrinks what you have to defend.

## Worked Example: Measuring and Reducing an Attack Surface

```python
services = [
    {"name": "https-web", "public": True, "needed_public": True},
    {"name": "postgres-db", "public": True, "needed_public": False},
    {"name": "admin-panel", "public": True, "needed_public": False},
    {"name": "internal-api", "public": False, "needed_public": False},
]

unnecessary = [s["name"] for s in services if s["public"] and not s["needed_public"]]
print("shrink surface by closing:", unnecessary)
```

**Exact output:**
```text
shrink surface by closing: ['postgres-db', 'admin-panel']
```

**Trace:**
1. `https-web` is public and genuinely needs to be public.
2. `postgres-db` and `admin-panel` are exposed publicly even though they do not need public access -> closing them cuts the public attack surface from 3 services down to 1!

<!-- page -->

## Automated Bots Don't Care Who You Are

> **Watch out:** Never think "I'm just a small clinic or solo builder, nobody is targeting me." Automated botnets probe every IPv4 address on Earth within minutes of a new VPS coming online, testing default SSH passwords, exposed Docker APIs, and public `.env` files automatically.

<!-- page -->

## Key Points

- Know your realistic threat actors: 24/7 automated scanners, cybercrime (ransomware/phishing), and accidental insiders.
- An **attack vector** is the entry path; your **attack surface** is every exposed port, URL, account, and integration.
- Shrinking the attack surface is the highest-leverage defense in security.
