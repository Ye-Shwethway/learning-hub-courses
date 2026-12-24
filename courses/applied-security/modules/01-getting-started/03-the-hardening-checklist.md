# The Hardening Checklist

## Explain: a baseline you can re-check, not a vibe

**Hardening** means reducing a system to a known, defensible baseline: only needed services, strong authentication, least privilege, current patches, tight file permissions, backups, and logging you actually read. A **checklist** turns that into items that are each either verified, failed, or unknown — because "I think I set that up months ago" is how password SSH quietly survives on a second VPS.

The rule of this course: **verify, don't assume**. Every checklist item names the command or screen that proves it *now*, on *this* host. Settings drift: updates reset configs, a quick fix opens a port "temporarily", a new service binds publicly by default.

<!-- page -->

## Example: a checklist that refuses to guess

```python
checks = {"ssh_key_only": True, "firewall_on": True,
          "auto_updates": None, "backups_tested": False}

def status(checks):
    failed = [k for k, v in checks.items() if v is False]
    unknown = [k for k, v in checks.items() if v is None]
    return {"ready": not failed and not unknown,
            "failed": sorted(failed), "unknown": sorted(unknown)}

print(status(checks))
# {'ready': False, 'failed': ['backups_tested'], 'unknown': ['auto_updates']}
```

## Trace

`backups_tested` is `False`, so it lands in `failed`. `auto_updates` is `None` — nobody checked — so it lands in `unknown`, and `ready` is `False` because either list being non-empty blocks it. The important design choice: unknown is **not** treated as passing. A checklist that defaults missing evidence to green manufactures confidence.

<!-- page -->

## Explain: order of work and evidence

Work outside-in: exposure first (what is public?), then authentication (who can get in?), then privilege (what can they do?), then patching, permissions, backups, and monitoring. For each item record the evidence — command output, date, host — so next month's re-check compares against facts, not memory. Re-run the whole checklist after any big change: new service, new user, OS upgrade, incident.

Watch out: a checklist copied from the internet can mislead if it assumes a different OS, init system, or threat model. Adapt each item until you can state what it protects on *your* host and how you verified it. Also beware the one-host trap: hardening the main VPS while the second VPS, the hospital PC, or a cloud account stays soft leaves the chain's weakest link in place.

<!-- page -->

## Key Points

- Hardening = a known baseline: minimal services, strong auth, least privilege, patches, permissions, backups, logging.
- Checklist items are verified, failed, or unknown — unknown never counts as passing.
- Verify with evidence on this host, now; settings drift and temporary fixes persist.
- Work outside-in: exposure, authentication, privilege, then the rest.
- Re-run the full checklist after big changes, on every host and account.
