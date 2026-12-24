# DNS: Names, Hosts Files, Queries, and Records

Humans remember names like `clinic.example.com`; routers need IP addresses like `203.0.113.10`. **DNS (Domain Name System)** is the internet's distributed phonebook that translates domain names into IP addresses.

Domain names read from right to left in a tree:
- **Root (`.`)** -> **TLD (Top-Level Domain)** like `.com` or `.org` -> **Domain** (`example.com`) -> **Host/Subdomain** (`clinic.example.com`).

Before asking a DNS server, your OS checks its local **hosts file** (`/etc/hosts` on Linux, `C:\Windows\System32\drivers\etc\hosts` on Windows) and its local **DNS cache**. If not found, your stub resolver sends a **recursive query** to your configured DNS resolver (e.g., `1.1.1.1` or your router), which walks Root -> TLD -> Authoritative server and caches the answer for its **TTL (Time to Live)** seconds.

Core **DNS resource records**:
- **`A`:** maps a name to an **IPv4** address.
- **`AAAA`:** maps a name to an **IPv6** address.
- **`CNAME`:** alias pointing one name to another canonical name (`www.example.com -> example.com`).
- **`MX`:** specifies the mail server for a domain.
- **`TXT`:** arbitrary text (used for domain ownership proof and email anti-spoofing like SPF/DKIM).

## Worked Example: Resolving Names Through Hosts File, CNAME, and A Records

```python
hosts_file = {"intranet.local": "10.0.0.50"}
zone_records = {
    ("www.clinic.org", "CNAME"): "clinic.org",
    ("clinic.org", "A"): "203.0.113.42",
    ("clinic.org", "MX"): "mail.clinic.org",
}

def resolve_a(name: str) -> str | None:
    if name in hosts_file:
        return hosts_file[name]
    cur = name
    seen = set()
    while (cur, "CNAME") in zone_records and cur not in seen:
        seen.add(cur)
        cur = zone_records[(cur, "CNAME")]
    return zone_records.get((cur, "A"))

print("intranet.local ->", resolve_a("intranet.local"))
print("www.clinic.org ->", resolve_a("www.clinic.org"))
```

**Exact output:**
```text
intranet.local -> 10.0.0.50
www.clinic.org -> 203.0.113.42
```

**Trace:**
1. `intranet.local` matches the local `hosts_file` immediately -> `10.0.0.50` without touching DNS.
2. `www.clinic.org` follows its `CNAME` alias to `clinic.org`, then looks up the `A` record -> `203.0.113.42`.

<!-- page -->

## Stale DNS Caches and the Hosts File Trap

> **Watch out:** When you move a website to a new VPS IP, users may still hit the **old** IP until the old record's **TTL** expires in DNS caches! Lower the TTL (e.g., to 300 seconds) *before* migrating. Also remember that a forgotten entry in your local `hosts` file overrides real DNS silently — if a site loads for everyone except your laptop, check your `hosts` file!

<!-- page -->

## Key Points

- **DNS** translates domain names into IP addresses hierarchically (Root -> TLD -> Authoritative server), caching answers for **TTL** seconds.
- Local **hosts files** are checked before DNS servers.
- Know the five core records: **`A`** (IPv4), **`AAAA`** (IPv6), **`CNAME`** (alias), **`MX`** (mail), **`TXT`** (verification/SPF).
