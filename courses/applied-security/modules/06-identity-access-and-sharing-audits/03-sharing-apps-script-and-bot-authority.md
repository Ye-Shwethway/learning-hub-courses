# Case Study: Sharing Audits, Apps Script, and Bot Tool Authority

> **Case-Study Addition** (tied to Security+ Ch 8 — Identity & Access Management): applies least privilege, DAC oversharing, and approval gates to Google Drive sharing, Apps Script web apps, and an AI assistant like Orison Bot.

## Hidden Oversharing in Drive and Apps Script

Because cloud folders use Discretionary Access Control (DAC), one hurried click can turn a private spreadsheet into a public leak:
- **"Anyone with the link" on Drive:** the link is not a secret — anyone who forwards it, pastes it into a group chat, or opens it on a shared computer exposes the file without authentication.
- **Google Apps Script deployed as "Execute as: Me" + "Who has access: Anyone":** any anonymous visitor on the internet who discovers the URL can trigger code running with **your** Drive and Gmail permissions.

## Bot Tool Authority and Approval Gates

An AI assistant with tools (like **Orison Bot**) is effectively a **service account** that can read files, send messages, or run commands. Because an attacker can hide instructions inside an email or webpage (**prompt injection**), a bot must never have unconstrained authority.

Safe bot design splits actions into tiers:
- **Read-only actions** (checking status, reading approved files): low impact, allowed automatically.
- **State-changing or external actions** (sending emails, deleting files, pushing code, modifying server config): require an explicit **human approval gate** before execution.

<!-- page -->

## Worked Example: Auditing Drive Links and Bot Actions

Let's combine both audits in one script: flagging public Drive/Apps Script items and enforcing an approval gate on high-impact bot tool calls.

```python
SENSITIVE_TAGS = {"patient", "payroll", "credentials"}
APPROVAL_REQUIRED_TOOLS = {"send_email", "delete_file", "run_shell", "deploy"}

def audit_shared_items(items: list[dict]) -> list[str]:
    flagged = []
    for item in items:
        is_public = item["access"] == "anyone"
        is_dangerous_script = item["kind"] == "apps_script" and item["execute_as"] == "owner" and is_public
        is_sensitive_public = is_public and bool(set(item["tags"]) & SENSITIVE_TAGS)
        if is_dangerous_script or is_sensitive_public:
            flagged.append(item["name"])
    return sorted(flagged)

def check_bot_action(tool: str, human_approved: bool) -> str:
    if tool in APPROVAL_REQUIRED_TOOLS and not human_approved:
        return "BLOCKED_NEEDS_APPROVAL"
    return "ALLOW"

items = [
    {"name": "Public Brochure", "kind": "doc", "access": "anyone", "tags": ["marketing"]},
    {"name": "Staff Payroll", "kind": "sheet", "access": "anyone", "tags": ["payroll"]},
    {"name": "Form Receiver", "kind": "apps_script", "access": "anyone", "execute_as": "owner", "tags": ["forms"]},
]

print("flagged_items:", audit_shared_items(items))
print("bot_read:", check_bot_action("read_note", False))
print("bot_send_no_ok:", check_bot_action("send_email", False))
print("bot_send_ok:", check_bot_action("send_email", True))
```

Output:
```text
flagged_items: ['Form Receiver', 'Staff Payroll']
bot_read: ALLOW
bot_send_no_ok: BLOCKED_NEEDS_APPROVAL
bot_send_ok: ALLOW
```

**Trace:** `Public Brochure` is intentionally public marketing material, so it passes. `Staff Payroll` has a sensitive tag with `"anyone"` access → flagged. `Form Receiver` is an Apps Script running as `"owner"` accessible to `"anyone"` → flagged. For the bot, `read_note` is allowed directly, while `send_email` is blocked until `human_approved` is `True`.

<!-- page -->

## Practical Checklist

Watch out: **Never assume a long random Apps Script URL is "secret enough."** URLs end up in browser history, referer headers, and screenshots. If a web endpoint executes with your permissions, require authentication or a signed token, validate every input, and restrict its scope to a single dedicated folder or sheet.

## Key Points
- Audit cloud drives regularly for **"Anyone with the link"** on sensitive documents.
- Avoid deploying Apps Script as **"Execute as: Me" + "Anyone"** unless the script is strictly minimal, input-validated, and isolated from your main Drive.
- Treat AI bots as privileged service accounts: give narrow tool scopes and require **human approval gates** for destructive or external actions.
- Approval for one action never grants blanket approval for unrelated actions.