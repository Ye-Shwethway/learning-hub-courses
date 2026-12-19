# Capstone Part 2: Auditing Controls & Hardening

Now audit a full deployment configuration dict checking every core control you learned across Modules 01–09:
1. **Transport:** login URL uses `https://` (not plain `http://`).
2. **Firewall:** no non-web ports (`!= 80, 443`) open to `0.0.0.0/0`.
3. **Router:** admin password is not default (`admin`, `password`, `123456`) and differs from Wi-Fi passphrase.
4. **Auth:** passwords stored with a strong slow hash (`pbkdf2_sha256$` / `scrypt$` / `argon2`), and session cookies carry `HttpOnly` + `Secure` + `SameSite`!

<!-- page -->

## Complete Worked Example: Automated Hardening Audit

```python
def audit_config(cfg):
    issues = []
    if not cfg["login_url"].startswith("https://"):
        issues.append("plaintext_login")
    if cfg["router_admin_pw"] == cfg["wifi_pw"] or cfg["router_admin_pw"] in ("admin", "password"):
        issues.append("weak_router_admin")
    if not cfg["pw_hash_sample"].startswith(("pbkdf2_sha256$", "scrypt$", "argon2")):
        issues.append("weak_password_hash")
    return issues

bad = {"login_url": "http://clinic.local/login", "router_admin_pw": "admin", "wifi_pw": "StrongWifi#99", "pw_hash_sample": "plaintext123"}
print(audit_config(bad))  # ['plaintext_login', 'weak_router_admin', 'weak_password_hash']
```

<!-- page -->

## Single-Control Fallacy Trap

**Watch out:**
- **Stopping after enabling HTTPS while leaving PostgreSQL open on `0.0.0.0/0`:** Security is only as strong as the weakest exposed layer — audit every control systematically!

## Key Points
- Codify your security checklist as an automated audit function so regressions are caught immediately.
- Verify HTTPS, firewall rules, router/Wi-Fi credential separation, strong password hashing, and secure cookies together.
