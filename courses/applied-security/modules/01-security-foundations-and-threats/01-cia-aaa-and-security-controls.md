# Security Objectives (CIA/AAA) and Control Categories

Every security decision in *CompTIA Security+* starts with two core frameworks:
- **The CIA Triad:** **Confidentiality** (only authorized people read data), **Integrity** (data cannot be secretly modified), and **Availability** (systems stay reachable when needed) — plus **Non-repudiation** (proving who performed an action so they cannot deny it later).
- **AAA:** **Authentication** (proving identity), **Authorization** (enforcing permissions), and **Accounting** (audit logs).

To protect systems, engineers combine **security control categories**:
- **Technical controls:** software/hardware enforcement (firewalls, SSH keys, encryption, MFA).
- **Operational controls:** day-to-day human procedures (backup restore drills, callback checks).
- **Managerial / Administrative controls:** written policies, access reviews, risk assessments.
- **Physical controls:** locked doors, server racks, camera badges.

And by **function**: **Preventive** (stops an attack before it happens, e.g., firewall), **Detective** (spots an attack, e.g., logs/alerts), **Corrective** (recovers after, e.g., restoring a backup), and **Deterrent** (discourages attackers).

## Worked Example: Classifying Controls by Category and Function

```python
controls = [
    {"name": "UFW default-deny firewall", "category": "Technical", "function": "Preventive"},
    {"name": "Auth log alerting", "category": "Technical", "function": "Detective"},
    {"name": "Offsite backup restore", "category": "Operational", "function": "Corrective"},
    {"name": "Quarterly access audit", "category": "Managerial", "function": "Detective"},
]

by_fn = {}
for c in controls:
    by_fn.setdefault(c["function"], []).append(c["name"])
for fn, names in sorted(by_fn.items()):
    print(f"{fn}: {names}")
```

**Exact output:**
```text
Corrective: ['Offsite backup restore']
Detective: ['Auth log alerting', 'Quarterly access audit']
Preventive: ['UFW default-deny firewall']
```

**Trace:**
1. Each control has both a **category** (how it is built: Technical, Operational, Managerial, Physical) and a **function** (when it acts: Preventive, Detective, Corrective).
2. Grouping by function shows defense in depth: a firewall *prevents*, logs *detect*, and backups *correct*.

<!-- page -->

## Relying Only on Preventive Controls

> **Watch out:** No preventive control is 100% perfect! If you build only preventive walls (firewall + passwords) and skip **detective** controls (logs/audits) and **corrective** controls (tested backups), you will neither notice a breach nor recover cleanly when something slips through.

<!-- page -->

## Key Points

- Core security goals: **Confidentiality, Integrity, Availability** (+ **Non-repudiation**) and **AAA** (Authentication, Authorization, Accounting).
- Security controls span 4 categories (**Technical, Operational, Managerial, Physical**) and 4 functions (**Preventive, Detective, Corrective, Deterrent**).
- Strong security layers preventive, detective, and corrective controls together.
