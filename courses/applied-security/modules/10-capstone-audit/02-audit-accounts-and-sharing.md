## Explain

Servers get audited; accounts get forgotten. This lesson walks the sharing surfaces: **Drive** folders shared with people who no longer need them, **GitHub** collaborators and deploy keys on repos, the **bot allowlist** of Telegram chats and users it serves, and a **token inventory** — every API key, bot token, and app password, where it lives, what it can do, and when it expires or was last rotated.

The method is the same everywhere: list who has access, compare against who should, and remove the difference. Sharing links set to 'anyone with the link' deserve special suspicion for hospital files; named people with the least role they need is the safer default. For tokens, the inventory is the control: a token nobody remembers creating is a token nobody will rotate after a leak. Note each token's scope — a trade-only key with withdrawals off is a different risk from a full-access key, and the inventory should say so.

Your bot deserves the same discipline: it serves only you and approved groups, stays silent elsewhere, and new members join only with prior approval. Auditing means reading the live allowlist, not trusting that it still matches your intention.

<!-- page -->

## Example

```python
def stale_access(members, allowed):
    return sorted(set(members) - set(allowed))

drive = ["creator", "staff-a", "old-helper", "staff-a"]
allowed = ["creator", "staff-a"]
print(stale_access(drive, allowed))

tokens = [("bot", 90), ("mexc-trade", 20), ("drive-api", 300)]
print([name for name, days in tokens if days <= 30])
```

<!-- page -->

## Trace

The Drive list contains a duplicate and one person no longer approved. Converting to sets removes the duplicate, subtracting the allowed set leaves only `old-helper`, and sorting gives a stable report line. The token list comprehension then filters by days until expiry and flags `mexc-trade`, the token expiring within thirty days, so rotation can be scheduled before it breaks a live job. Both checks share one idea: compare live access against intended access, and act on the difference.

## Watch out

Do not remove access blindly during a live workflow — check whether staff still depend on that share this week, then remove or downgrade with notice. And never paste token values into the inventory; record names, scope, and dates, not secrets.

<!-- page -->

## Key Points

- Audit Drive sharing, GitHub collaborators, bot allowlists, and tokens.
- Compare live access with intended access; remove the difference.
- Prefer named people and least role over anyone-with-the-link.
- Token inventory records name, scope, and expiry — never the secret value.