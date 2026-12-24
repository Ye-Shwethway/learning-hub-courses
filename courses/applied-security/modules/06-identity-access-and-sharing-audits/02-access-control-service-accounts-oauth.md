# Access Control Models, Service Accounts, and OAuth Scopes

## Authorization: Least Privilege in Practice

Once a user is authenticated, **authorization** decides what they are allowed to do. The guiding rule is **least privilege**: every human, script, and service account receives only the exact permissions needed for its job — nothing extra.

Security+ highlights several access control models you will meet in real systems:
- **RBAC (Role-Based Access Control):** permissions attach to roles (`nurse`, `billing`, `admin`), and users are assigned roles. Easy to audit and maintain.
- **DAC (Discretionary Access Control):** the file owner decides who can read or edit it (like Google Drive sharing or standard Linux file permissions). Flexible, but easy to overshare.
- **ABAC (Attribute-Based Access Control):** rules combine attributes like role, time of day, and device health.

## Service Accounts and OAuth Scopes

Automated scripts and bots do not sit at a keyboard; they use **service accounts** or **OAuth tokens**. **OAuth** is an authorization standard that lets an app ask for narrow permissions called **scopes** (for example, `drive.file` for only files the app created, instead of `drive` for your entire Google Drive).

<!-- page -->

## Worked Example: Checking RBAC Permissions and OAuth Over-Scoping

Let's model both a simple RBAC check and an OAuth scope auditor that flags overly broad tokens.

```python
ROLE_PERMS = {
    "viewer": {"read_report"},
    "editor": {"read_report", "edit_form"},
    "admin": {"read_report", "edit_form", "delete_user"},
}

DANGEROUS_SCOPES = {"drive", "mail.full", "repo.admin"}

def can_perform(role: str, action: str) -> bool:
    return action in ROLE_PERMS.get(role, set())

def over_scoped_tokens(tokens: list[dict]) -> list[str]:
    flagged = []
    for t in tokens:
        if set(t["scopes"]) & DANGEROUS_SCOPES:
            flagged.append(t["name"])
    return sorted(flagged)

tokens = [
    {"name": "form-sync", "scopes": ["drive.file"]},
    {"name": "old-backup-script", "scopes": ["drive", "mail.full"]},
]

print("viewer_edit:", can_perform("viewer", "edit_form"))
print("editor_edit:", can_perform("editor", "edit_form"))
print("flagged_tokens:", over_scoped_tokens(tokens))
```

Output:
```text
viewer_edit: False
editor_edit: True
flagged_tokens: ['old-backup-script']
```

**Trace:** `can_perform` looks up the role's allowed set in `ROLE_PERMS`; unknown roles safely default to an empty set (`deny by default`). For OAuth tokens, set intersection (`&`) spots any token holding a dangerous broad scope, flagging `old-backup-script` while leaving narrow `form-sync` clean.

<!-- page -->

## Privilege Creep

Over months, people change jobs and scripts gain new features, while old permissions are rarely removed. This slow accumulation is called **privilege creep**. Scheduled permission reviews (quarterly for admins and service accounts) keep it under control.

Watch out: **Never reuse one "master" API token across multiple bots or scripts.** If one minor script is compromised or accidentally logged, a shared master token exposes every service it touches, and revoking it breaks all your other automations at once.

## Key Points
- **Least privilege** applies equally to humans, service accounts, and OAuth tokens.
- **RBAC** groups permissions into roles; **DAC** lets owners share items (watch for accidental oversharing).
- Always request the narrowest **OAuth scope** (`drive.file` over full `drive`, read-only over read-write).
- Issue separate, narrowly scoped tokens per script so one leak does not become a total compromise.