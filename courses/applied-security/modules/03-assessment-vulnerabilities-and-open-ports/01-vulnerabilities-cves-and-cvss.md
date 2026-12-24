# Vulnerability Management, CVEs, and Severity Scoring

A **vulnerability** is a weakness in software, configuration, or process that an attacker could exploit. To track known software flaws consistently across the globe, every public flaw receives a unique **CVE ID** (Common Vulnerabilities and Exposures, e.g., `CVE-2026-12345`).

Each CVE is scored from `0.0` to `10.0` using **CVSS** (Common Vulnerability Scoring System):
- **`0.1–3.9`:** Low
- **`4.0–6.9`:** Medium
- **`7.0–8.9`:** High
- **`9.0–10.0`:** Critical (often remotely exploitable with zero login required!)

A **zero-day** vulnerability is a flaw that attackers know about *before* a vendor patch exists. **Vulnerability management** is a continuous loop: Discover assets -> Scan/check versions -> Prioritize by CVSS + internet exposure -> Patch or mitigate -> Re-verify.

## Worked Example: Mapping CVSS Scores to Severity Bands and Patch SLAs

```python
def cvss_severity(score: float) -> str:
    if score >= 9.0:
        return "Critical"
    if score >= 7.0:
        return "High"
    if score >= 4.0:
        return "Medium"
    if score > 0.0:
        return "Low"
    return "None"

for s in (9.8, 7.5, 5.3, 2.1):
    print(f"CVSS {s} -> {cvss_severity(s)}")
```

**Exact output:**
```text
CVSS 9.8 -> Critical
CVSS 7.5 -> High
CVSS 5.3 -> Medium
CVSS 2.1 -> Low
```

**Trace:**
1. `9.8` falls in `>= 9.0` -> `Critical` (patch immediately!).
2. `7.5` -> `High`, `5.3` -> `Medium`, `2.1` -> `Low`.

<!-- page -->

## CVSS Score Alone Is Not Context

> **Watch out:** A `7.5` High flaw on an **internet-facing web server** is far more urgent than a `9.0` Critical flaw on an air-gapped machine nobody can reach! Always combine **CVSS severity** with **exposure** (is it reachable from the internet?) and **exploitability** (is it actively exploited in the wild?).

<!-- page -->

## Key Points

- Public flaws are tracked by **CVE ID** and rated `0.0–10.0` via **CVSS** (Low / Medium / High / Critical).
- Prioritize patching by combining CVSS score + internet exposure + active exploitation.
