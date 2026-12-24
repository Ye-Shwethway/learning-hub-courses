# Case Study: Linux Users, sudo, Non-Root Services, and File Permissions

> **Case-Study Addition** (tied to Security+ Ch 11 — Endpoint & OS Hardening): practical Linux server hardening steps for your two VPS servers — separate admin user, `sudo`, dedicated non-root service accounts, strict `chmod` permissions, and `unattended-upgrades`.

## Never Live as `root`

On a fresh VPS, the provider often hands you the `root` account. Step one of hardening is creating a normal named admin user (for example, `adminuser`) in the `sudo` group so you only elevate for specific commands (`sudo apt update`) and every elevated command is logged.

Equally important: **run each web app or bot as its own non-root service user** (for example, `formsapp` or `orisonbot` with `/usr/sbin/nologin`). If a bug in the forms server lets an attacker run code, they are trapped inside `formsapp`'s narrow folder instead of owning the entire VPS.

## Linux File Permissions (`chmod`)

Linux permissions use three digits (octal) for **Owner**, **Group**, and **Others**, where `4 = read`, `2 = write`, `1 = execute`:
- `600` (`rw-------`): owner can read/write; nobody else can even read. **Mandatory for `.env` files and SSH private keys.**
- `644` (`rw-r--r--`): owner can read/write; others read-only (fine for normal config/web assets, never for secrets).
- `700` (`rwx------`): owner only (mandatory for `~/.ssh` directory).
- `777` (`rwxrwxrwx`): everyone on the server can read, modify, and execute — **never use `chmod 777` to "fix" a permission error**.

<!-- page -->

## Worked Example: Auditing Linux Secret File Modes and Service Users

Let's write a small checker that verifies `.env` and key files are locked down (`600` or `400`) and that systemd services do not run as `root`.

```python
def audit_vps_host(secret_files: list[dict], services: list[dict]) -> list[str]:
    issues = []
    for f in secret_files:
        if f["mode"] not in ("600", "400"):
            issues.append(f"loose_secret_mode:{f['path']}:{f['mode']}")
    for s in services:
        if s["user"] == "root":
            issues.append(f"root_service:{s['name']}")
    return sorted(issues)

secrets = [
    {"path": "/srv/forms/.env", "mode": "644"},
    {"path": "/home/admin/.ssh/id_ed25519", "mode": "600"},
]
svcs = [
    {"name": "forms-web", "user": "formsapp"},
    {"name": "orison-bot", "user": "root"},
]

print(audit_vps_host(secrets, svcs))
```

Output:
```text
['loose_secret_mode:/srv/forms/.env:644', 'root_service:orison-bot']
```

**Trace:** `/srv/forms/.env` has mode `644`, which lets any local user on the VPS read your database password and API keys → flagged. `orison-bot` runs as `root` instead of a dedicated `orisonbot` user → flagged. The SSH key at `600` and `forms-web` running as `formsapp` pass cleanly.

<!-- page -->

## Automatic Security Updates

On Ubuntu/Debian VPS servers, enable `unattended-upgrades` (`sudo apt install unattended-upgrades && sudo dpkg-reconfigure unattended-upgrades`) so critical OS security patches apply automatically instead of waiting for manual logins.

Watch out: **Never "fix" a permission-denied error by running `chmod -R 777`.** Making a directory world-writable lets any compromised service on the server overwrite your app code or plant backdoors. Instead, set the right owner (`chown appuser:appuser`) and minimal mode (`640`/`750` or `600`/`700`).

## Key Points
- Create a named `sudo` admin user; do not work day-to-day as `root`.
- Run each application/bot under its own dedicated **non-root** systemd user (`User=formsapp`).
- Lock secret files (`.env`, private keys) to `chmod 600` and `~/.ssh` to `chmod 700`; never use `chmod 777`.
- Enable `unattended-upgrades` on Ubuntu/Debian VPS servers for automatic security patching.