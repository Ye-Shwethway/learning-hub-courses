## Explain

An audit that ends in a pile of notes changes nothing. The report turns findings into decisions. Grade each finding by **severity**: critical means actively exploitable or already exploited with sensitive data at stake; high means exposed and sensitive; medium means one of those; low means hygiene. Severity is about risk, not about how interesting the finding is.

Then split the work. **Fix safe things now**: tighten an env file to `600`, remove a stale share, close an unjustified port after checking dependencies — reversible, low-risk fixes should not wait for a meeting. **Escalate decisions**: anything involving money, irreversible steps, hospital workflow changes, or other people's access goes to the Creator as a decision with options and a recommendation, not as a silent change. Every report ends with a **residual-risk line**: what remains exposed even after fixes, stated plainly. Finally, set the **cadence**: audits repeat — monthly for accounts and tokens, after any incident, and whenever a new system launches. A one-time audit decays the day it is written.

<!-- page -->

## Example

```python
def action_lists(findings):
    fix_now, escalate = [], []
    for name, severity, safe in findings:
        if safe and severity in ("medium", "low"):
            fix_now.append(name)
        else:
            escalate.append(name)
    return {"fix_now": fix_now, "escalate": escalate}

report = [("env mode 644", "medium", True),
          ("unknown ssh user", "critical", False),
          ("stale drive share", "low", True)]
print(action_lists(report))
```

<!-- page -->

## Trace

The env file is medium severity and safe to fix, so it lands in `fix_now`. The unknown SSH user is critical and not safe to touch blindly — it might be an attacker or a forgotten service — so it escalates for a decision. The stale Drive share is low and safe, so it joins `fix_now`. The printed dictionary is the report in miniature: two fixes done today, one decision waiting, nothing silently dropped.

## Watch out

Do not inflate every finding to critical; if everything is critical, nothing is. Do not bury a critical finding under pages of low ones — decisive facts first. And never write 'fully secure' as the conclusion; write the residual risk you actually accept.

<!-- page -->

## Key Points

- Grade severity by exploitability and sensitivity, not interest.
- Fix safe, reversible findings now; escalate money, irreversible, and workflow decisions.
- End with an honest residual-risk line, never 'fully secure'.
- Repeat on a cadence: monthly, after incidents, at every launch.