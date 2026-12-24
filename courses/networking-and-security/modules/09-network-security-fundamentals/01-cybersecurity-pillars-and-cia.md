# Why Small Networks Need Security: CIA Triad & NIST CSF

Small businesses and clinics often assume "we are too small for hackers to care." In reality, attackers run **automated internet scanners** 24/7 looking for any unpatched router, weak password, or exposed port — size does not protect you!

All cybersecurity goals rest on the **CIA Triad**:
- **Confidentiality:** only authorized people can read sensitive data (e.g., patient records encrypted in transit and at rest).
- **Integrity:** data has not been secretly altered or corrupted (e.g., checksums, signatures, audit logs).
- **Availability:** systems and data are reachable when staff actually need them (e.g., backups and redundancy against ransomware or power loss).

The **NIST Cybersecurity Framework (CSF)** organizes practical defense into simple stages: **Identify** your assets, **Protect** them, **Detect** intrusions, **Respond** to incidents, and **Recover** cleanly.

## Worked Example: Classifying Incidents by CIA Triad Pillar

```python
incidents = [
    ("patient spreadsheet leaked publicly", "Confidentiality"),
    ("billing amount silently altered in DB", "Integrity"),
    ("ransomware locked server during clinic hours", "Availability"),
]

counts = {"Confidentiality": 0, "Integrity": 0, "Availability": 0}
for desc, pillar in incidents:
    counts[pillar] += 1
    print(f"[{pillar}] {desc}")
print("totals:", counts)
```

**Exact output:**
```text
[Confidentiality] patient spreadsheet leaked publicly
[Integrity] billing amount silently altered in DB
[Availability] ransomware locked server during clinic hours
totals: {'Confidentiality': 1, 'Integrity': 1, 'Availability': 1}
```

**Trace:**
1. A public leak breaks **Confidentiality** (unauthorized disclosure).
2. A silent alteration breaks **Integrity** (untrusted data).
3. Locking systems offline breaks **Availability** (and ransomware often breaks Confidentiality too if data is stolen first!).

<!-- page -->

## Security Through Obscurity Never Holds

> **Watch out:** **Security through obscurity** (thinking "nobody will guess my secret port `8447` or my obscure URL") fails against automated internet scanners that probe all 65,535 ports on every public IP in minutes. Real security relies on strong authentication, encryption, least privilege, and layered defenses (**defense in depth**).

<!-- page -->

## Key Points

- Automated scanners attack small networks and personal VPS servers constantly — being small is not protection.
- The **CIA Triad** covers **Confidentiality** (privacy), **Integrity** (accuracy), and **Availability** (uptime).
- **Defense in depth** layers multiple controls (firewall + MFA + backups) so no single failure is catastrophic.
