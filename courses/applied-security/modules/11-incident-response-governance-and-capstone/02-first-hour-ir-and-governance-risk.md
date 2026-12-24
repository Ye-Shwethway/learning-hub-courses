# First-Hour IR Playbook, Risk Management, and Governance

> **Case-Study Addition** (tied to Security+ Ch 15–17 — Incident Response, Governance & Risk): combines Security+ risk/policy concepts with a calm, concrete first-hour incident playbook for a leaked secret or compromised VPS.

## Risk Management in Plain English

Every security decision balances **likelihood** and **impact**. Security+ defines four ways to handle any identified **risk**:
- **Mitigate (reduce):** add a control to lower likelihood or impact (e.g., turn on MFA, enable UFW).
- **Transfer (share):** shift financial impact to another party (e.g., cyber insurance or a managed provider).
- **Avoid:** stop doing the risky activity altogether (e.g., delete an unused public admin panel).
- **Accept:** consciously decide the cost of fixing outweighs the low risk — documented, never accidental.

## Governance, Policies, and Data Classification

Simple written **policies** (like a 1-page Acceptable Use Policy and a deepfake callback rule) make expectations clear to staff. **Data classification** labels data by sensitivity (**Public**, **Internal**, **Confidential/Restricted** such as patient records and credentials) so sensitive data automatically gets stricter sharing and backup rules.

## First-Hour Playbook: Leaked API Key or Compromised Account

1. **Minute 0–10 (Contain):** revoke/rotate the leaked key or token immediately; revoke active sessions and change the password + verify MFA on the affected account.
2. **Minute 10–30 (Scope):** check audit logs to see what the key/account accessed between exposure and revocation; check for newly added SSH keys, OAuth apps, or mail forwarding rules (**persistence**).
3. **Minute 30–60 (Fix & Record):** fix how the leak happened (add to `.gitignore`, tighten permissions), write a 5-line incident note (what happened, when, what was rotated, what changed).

<!-- page -->

## Worked Example: Risk Scoring and Response Selection

Let's write a small risk matrix calculator that multiplies `likelihood` (1–5) by `impact` (1–5) and recommends a risk tier (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`).

```python
def risk_tier(likelihood: int, impact: int) -> str:
    score = likelihood * impact
    if score >= 16:
        return "CRITICAL"
    if score >= 10:
        return "HIGH"
    if score >= 5:
        return "MEDIUM"
    return "LOW"

risks = [
    ("ssh_password_open", 5, 5),
    ("missing_backup_drill", 3, 4),
    ("public_brochure_typo", 2, 1),
]

for name, lik, imp in risks:
    print(name, lik * imp, risk_tier(lik, imp))
```

Output:
```text
ssh_password_open 25 CRITICAL
missing_backup_drill 12 HIGH
public_brochure_typo 2 LOW
```

**Trace:** `ssh_password_open` scores `5 * 5 = 25` (`CRITICAL` — mitigate immediately). `missing_backup_drill` scores `3 * 4 = 12` (`HIGH`). `public_brochure_typo` scores `2 * 1 = 2` (`LOW` — reasonable to accept or fix later).

<!-- page -->

## Watch Out for Silent Persistence After an Account Takeover

Watch out: **Changing a compromised email or VPS password is NOT enough.** Attackers routinely add a hidden email forwarding rule, a rogue OAuth app, or a second SSH key in `~/.ssh/authorized_keys` so they stay inside even after you reset the password. Always check for persistence during the first hour.

## Key Points
- Four risk responses: **Mitigate**, **Transfer**, **Avoid**, **Accept** (consciously).
- Classify data (**Public / Internal / Confidential**) so patient records and secrets always receive strict controls.
- First-hour leaked-key playbook: **revoke/rotate → check logs & persistence → fix root cause → write brief lessons note**.
- After any account compromise, inspect sessions, OAuth apps, mail-forwarding rules, and `authorized_keys`.