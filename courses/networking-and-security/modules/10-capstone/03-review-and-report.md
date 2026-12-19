# Capstone Part 3: Prioritized Security Audit Report

A great security audit ends with a concise, **severity-sorted report** (`HIGH` → `MEDIUM` → `LOW`) and a clear pass/fail verdict (`PASS` only when `HIGH == 0`).

<!-- page -->

## Complete Worked Example: Formatting a Security Audit Summary

```python
RANK = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}

def format_audit(findings):
    ordered = sorted(findings, key=lambda f: (RANK[f["severity"]], f["code"]))
    high_cnt = sum(1 for f in ordered if f["severity"] == "HIGH")
    verdict = "FAIL" if high_cnt > 0 else "PASS"
    lines = [f"Verdict: {verdict} (HIGH={high_cnt}, TOTAL={len(ordered)})"]
    for f in ordered:
        lines.append(f"[{f['severity']}] {f['code']}")
    return "\n".join(lines)

sample = [{"code": "weak_cookie", "severity": "MEDIUM"}, {"code": "exposed_port", "severity": "HIGH"}]
print(format_audit(sample))
```

<!-- page -->

## Alert-Fatigue Trap

**Watch out:**
- **Dumping 50 low-priority warnings ahead of 2 critical exposures:** Always sort `HIGH` findings to the very top so the operator closes exposed databases and plaintext logins *today* before tuning minor headers.

## Key Points
- Sort audit findings by severity (`HIGH` → `MEDIUM` → `LOW`) and fail the audit whenever any `HIGH` issue remains.
- You now have the practical networking and security foundations to reason about hospital LANs, home routers, and cloud VPS deployments with confidence!
