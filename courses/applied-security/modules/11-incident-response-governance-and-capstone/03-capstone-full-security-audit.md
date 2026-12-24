# Capstone: Full Security Audit of Your Systems

> **Capstone Case-Study** (integrates all 11 modules of Applied Security): combines identity/MFA, sharing audits, backups, Docker/supply-chain hygiene, Linux/SSH hardening, UFW/loopback exposure, and incident readiness into a single automated audit report for your own environment.

## Putting Every Layer Together

Security is not one giant wall — it is **defense in depth**: small, verifiable habits stacked across every layer of your real systems:
1. **Identity & Sharing:** strong MFA on every admin/email/cloud account; no sensitive Drive files shared with `"anyone"`; bot approval gates active.
2. **Backups & Recovery:** 3-2-1-1 copies with at least one offline/immutable copy; restore drill verified within 30 days.
3. **Containers & Supply Chain:** pinned image digests, no `docker.sock` mounted into web apps, non-root service users.
4. **Linux & Network:** SSH key-only (`PermitRootLogin no`, `PasswordAuthentication no`), `fail2ban` active, UFW default-deny, internal apps bound to `127.0.0.1`.
5. **Monitoring & IR:** UTC/NTP synced, logs reviewed, first-hour rotation checklist ready.

<!-- page -->

## Worked Example: Running an End-to-End Environment Audit

Let's build a clean summary scorer that inspects a snapshot of a small environment (two VPS servers, backups, and cloud sharing) and prints a prioritized finding report.

```python
def run_full_audit(env: dict) -> dict:
    findings = []
    if not env["admin_mfa"]:
        findings.append(("CRITICAL", "admin_mfa_missing"))
    if env["ssh_password_auth"]:
        findings.append(("CRITICAL", "ssh_password_enabled"))
    if env["docker_sock_in_webapp"]:
        findings.append(("CRITICAL", "docker_sock_mounted"))
    if env["public_sensitive_links"] > 0:
        findings.append(("HIGH", "public_sensitive_drive_links"))
    if not env["ufw_enabled"]:
        findings.append(("HIGH", "ufw_disabled"))
    if not env["backup_3211"] or env["days_since_restore_drill"] > 30:
        findings.append(("HIGH", "backup_readiness_gap"))
    if env["non_loopback_internal_ports"]:
        findings.append(("HIGH", "loopback_law_violation"))
    grade = "PASS" if not findings else "ACTION_REQUIRED"
    return {"grade": grade, "count": len(findings), "findings": findings}

my_env = {
    "admin_mfa": True,
    "ssh_password_auth": False,
    "docker_sock_in_webapp": False,
    "public_sensitive_links": 1,
    "ufw_enabled": True,
    "backup_3211": True,
    "days_since_restore_drill": 14,
    "non_loopback_internal_ports": [],
}

print(run_full_audit(my_env))
```

Output:
```text
{'grade': 'ACTION_REQUIRED', 'count': 1, 'findings': [('HIGH', 'public_sensitive_drive_links')]}
```

**Trace:** Six of the seven checks pass cleanly, leaving one `HIGH` finding (`public_sensitive_drive_links`). Fixing that single Drive link turns the entire audit to `grade: 'PASS'`, `count: 0`.

<!-- page -->

## Making Security Sustainable

Watch out: **A one-time hardening weekend decays within six months without a lightweight recurring checklist.** Put a 20-minute monthly reminder on your calendar: check `reboot-required`, review `ss -tulpn`, spot-check Drive public links, and run one restore drill. Small regular checks beat heroic emergency cleanups every time.

## Key Points
- Combine every layer into one repeatable audit: **Identity/MFA → Sharing/Bots → Backups → Containers → Linux/SSH → UFW/Loopback → Logs/IR**.
- Fix **CRITICAL** findings first (open SSH passwords, missing admin MFA, `docker.sock` exposure), then **HIGH** findings.
- Repeat a short monthly security check so hardening does not drift over time.