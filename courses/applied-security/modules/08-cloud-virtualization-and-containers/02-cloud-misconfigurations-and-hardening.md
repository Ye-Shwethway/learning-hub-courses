# Cloud Misconfigurations, Metadata Services, and Hardening

## The #1 Cause of Cloud Breaches: Misconfiguration

Most cloud compromises do not use exotic zero-day exploits — they exploit simple configuration mistakes:
- **Public storage buckets:** leaving an S3 or object-storage bucket readable by `"public"` so anyone on the internet can download backups or patient PDFs.
- **Over-permissive security groups:** opening management ports (like SSH port 22 or database port 5432) to `0.0.0.0/0` (the entire internet) instead of restricting them.
- **Leaked cloud metadata:** cloud VMs expose an internal **metadata service** at `169.254.169.254` that hands out temporary instance credentials. If a web app has an SSRF bug (fetching user-supplied URLs), an attacker can trick the server into reading `169.254.169.254` unless the provider's safer token-based **IMDSv2** is enforced.
- **Shadow IT:** staff spinning up unapproved cloud accounts or free tools using work data without security review.

<!-- page -->

## Worked Example: Auditing Cloud Storage and Security Groups

Let's write a small cloud posture checker that flags public buckets containing private data and security-group rules exposing admin/database ports to `0.0.0.0/0`.

```python
SENSITIVE_PORTS = {22, 3306, 5432, 6379}

def audit_cloud(buckets: list[dict], fw_rules: list[dict]) -> list[str]:
    alerts = []
    for b in buckets:
        if b["public"] and not b["intended_public"]:
            alerts.append(f"public_bucket:{b['name']}")
    for r in fw_rules:
        if r["source"] == "0.0.0.0/0" and r["port"] in SENSITIVE_PORTS:
            alerts.append(f"open_port:{r['port']}")
    return sorted(alerts)

buckets = [
    {"name": "public-assets", "public": True, "intended_public": True},
    {"name": "vps-backups", "public": True, "intended_public": False},
]
rules = [
    {"port": 443, "source": "0.0.0.0/0"},
    {"port": 5432, "source": "0.0.0.0/0"},
]

print(audit_cloud(buckets, rules))
```

Output:
```text
['open_port:5432', 'public_bucket:vps-backups']
```

**Trace:** `public-assets` is intentionally public, and port `443` (HTTPS) is meant for public web traffic, so both pass. `vps-backups` is public by mistake, and PostgreSQL port `5432` is open to the whole world (`0.0.0.0/0`), so both are flagged.

<!-- page -->

## Infrastructure as Code (IaC) and Drift

Managing cloud settings by clicking around web consoles causes **configuration drift** — one server gets hardened and the next does not. Writing configs as text files (**Infrastructure as Code**, or repeatable shell/config scripts in version control) lets you review changes before applying them.

Watch out: **Deleting a cloud resource's web link does NOT make a public bucket private.** Always set explicit **Block Public Access** at the bucket/account level and verify with an unauthenticated test request.

## Key Points
- Public storage buckets and `0.0.0.0/0` database/admin ports are the most common cloud mistakes.
- Require **IMDSv2** (session-token metadata) where supported so SSRF bugs cannot steal instance tokens.
- Keep cloud configs repeatable and auditable to prevent **configuration drift**.
- Treat **shadow IT** (untracked staff cloud tools) as an inventory risk: give staff safe approved tools instead.