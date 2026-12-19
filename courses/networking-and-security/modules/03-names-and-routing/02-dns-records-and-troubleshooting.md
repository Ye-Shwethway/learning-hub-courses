# DNS Records, CNAME Chains, and TTL Caching

Each domain holds typed **DNS records**:
- **`A`** — maps a name to an **IPv4** address (`203.0.113.10`).
- **`AAAA`** — maps a name to an **IPv6** address.
- **`CNAME`** — aliases one name to another canonical name (`www.clinic.org → clinic.org`).
- **`MX`** — names the mail servers handling email for the domain.
- **`TXT`** — arbitrary text used for domain verification and email anti-spoofing (SPF/DKIM/DMARC).

Every record carries a **TTL (Time To Live, in seconds)**. Resolvers cache the record until `now >= cached_at + ttl`.

<!-- page -->

## Complete Worked Example: Following a CNAME Chain Offline

```python
zone = {
    ("www.clinic.org", "CNAME"): "app.clinic.org",
    ("app.clinic.org", "A"): "203.0.113.10",
}

def resolve_a(zone, name, max_hops=5):
    cur = name
    for _ in range(max_hops):
        if (cur, "A") in zone:
            return zone[(cur, "A")]
        if (cur, "CNAME") in zone:
            cur = zone[(cur, "CNAME")]
        else:
            return None
    return None

print(resolve_a(zone, "www.clinic.org"))  # 203.0.113.10
```

<!-- page -->

## Stale TTL Cache Trap

**Watch out:**
- **Migrating a VPS with a 24-hour (`86400s`) TTL:** If you move your server to a new IP while TTL is `86400`, half your staff will keep hitting the *old* server for up to 24 hours! Lower TTL to `60` or `300` seconds **a day before** migrating, then raise it back afterwards.

## Key Points
- `A` = IPv4, `AAAA` = IPv6, `CNAME` = alias, `MX` = mail, `TXT` = verification/SPF.
- DNS changes take up to the previous record's `TTL` to propagate everywhere.
