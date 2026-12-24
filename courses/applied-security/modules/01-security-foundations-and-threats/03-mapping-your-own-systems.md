# Case Study: Threat-Modeling Your Two VPS Servers, Bot & Forms

*(Applied Case Study — tied to Security+ Ch 1–2)*

Before hardening anything, you map **what you actually run** and what happens if each piece is compromised. Consider a realistic personal/clinic footprint:
1. **Two Linux VPS servers** (cloud IaaS hosts running web apps, bots, and databases): public IP exposed 24/7 -> top threats are SSH brute force, exposed internal ports, unpatched OS/containers, and stolen server secrets.
2. **Orison Bot** (an AI/automation assistant with tool access): top threats are prompt injection, over-privileged tokens, and unapproved destructive actions.
3. **Staff Forms Server** (web forms collecting operational/staff submissions): top threats are unauthenticated/guessable links, spam/abuse without rate limits, and injection via form fields.
4. **Cloud Drive & Accounts** (Google Drive / Apps Script / GitHub): top threats are overly broad "Anyone with the link" sharing, leaked PATs, and impersonation/phishing.

A simple **asset-threat map** turns vague anxiety into a prioritized checklist: highest-impact + internet-facing assets come first!

## Worked Example: Prioritizing Assets by Exposure and Impact

```python
assets = [
    {"name": "vps-prod", "internet_facing": True, "impact": 5},
    {"name": "staff-forms", "internet_facing": True, "impact": 4},
    {"name": "orison-bot", "internet_facing": False, "impact": 4},
    {"name": "local-notes", "internet_facing": False, "impact": 2},
]

ranked = sorted(assets, key=lambda a: (a["internet_facing"], a["impact"]), reverse=True)
for a in ranked:
    print(f"{a['name']:12s} public={str(a['internet_facing']):5s} impact={a['impact']}")
```

**Exact output:**
```text
vps-prod     public=True  impact=5
staff-forms  public=True  impact=4
orison-bot   public=False impact=4
local-notes  public=False impact=2
```

**Trace:**
1. Sorting by `(internet_facing, impact)` descending puts public, high-impact systems (`vps-prod`, `staff-forms`) at the top of your hardening queue.
2. Internal high-impact tools (`orison-bot`) come next, followed by low-impact local notes.

<!-- page -->

## You Cannot Defend What You Forgot You Deployed

> **Watch out:** Shadow/forgotten services ("that old test server or Apps Script I deployed six months ago") are classic breach entry points because nobody patches or monitors them. Maintain a short, living **asset inventory** of every VPS, bot, web form, and shared script you own — and shut down anything you no longer use.

<!-- page -->

## Key Points

- Threat modeling starts with a plain inventory of your real assets: VPS servers, bots, web forms, and cloud accounts.
- Prioritize hardening by **internet exposure** + **impact if compromised**.
- Decommissioning unused test servers and forgotten scripts eliminates risk at zero cost.
