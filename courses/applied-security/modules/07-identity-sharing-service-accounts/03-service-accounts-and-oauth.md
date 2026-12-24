## Explain

A service account is a non-human identity used by software. OAuth tokens and similar credentials let that software act without a person signing in each time. This convenience creates standing power: if a token leaks, whoever holds it may act as the service until the token expires or is revoked. Security therefore depends on **least privilege**, short lifetime, safe storage, monitoring, and reliable revocation.

Least privilege means each identity receives only the permissions, resources, and scopes its job requires. A reporting job that reads one folder should not own the whole drive. A backup job that writes snapshots should not delete production data or administer users. Separate identities per application and environment, so one compromise does not become every system's compromise, and so revoking one job does not break unrelated work.

Stale service accounts are dormant risk. Projects end, vendors leave, and test integrations are forgotten, yet their keys may remain valid. Inventory every account, owner, purpose, last use, permissions, and credential age. Disable first when uncertain, observe for breakage, then delete. Prefer short-lived, automatically issued credentials over long-lived downloadable keys. Where keys are unavoidable, store them in a secret manager, never in code, chat, spreadsheets, or shared documents.

<!-- page -->

## Example

Suppose a sync service requests scopes to read files, write files, and administer users, but its approved job is only to read and write one folder. The excess scope is the finding, even if the service is currently behaving. Permission is capability; attackers use capability, not intentions.

```python
requested = {"drive.read", "drive.write", "users.admin"}
allowed = {"drive.read", "drive.write"}

def excess_scopes(requested, allowed):
    return sorted(requested - allowed)

print(excess_scopes(requested, allowed))  # ['users.admin']
```

Scoped tokens should also be audience-bound where possible: a token meant for one service should not be accepted by another. Expiry limits the window after theft, while revocation ends access immediately when compromise is suspected. Rotation replaces credentials on a schedule and after staff or vendor changes, without waiting for an incident.

<!-- page -->

## Trace

The set subtraction removes `drive.read` and `drive.write` because both are allowed. Only `users.admin` remains, and sorting makes the report stable. The output names the exact excess to remove. In a real review you would also ask whether write access is needed at all, which folder the token can reach, who owns the account, when it last ran, and how quickly its credential can be revoked.

Revocation must be rehearsed. Know where tokens are issued, which systems cache them, and what breaks when they are withdrawn. During an incident, revoke first, then investigate; preserving a possibly stolen credential for convenience keeps the door open. Afterwards, issue a narrower replacement, review logs for use from unusual places or times, and record the new owner and review date.

## Watch out

- Deleting an application does not always delete its service account or keys.
- A token in a screenshot, log, or repository must be treated as exposed.
- Broad scopes granted “temporarily” tend to become permanent unless expiry is set.

## Key Points

- Give each service its own narrowly scoped, short-lived identity.
- Inventory owners, last use, permissions, and credential age; remove stale accounts.
- Store secrets safely and make revocation fast, known, and rehearsed.