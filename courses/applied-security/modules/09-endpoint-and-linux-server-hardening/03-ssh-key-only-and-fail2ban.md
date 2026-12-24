# Case Study: SSH Key-Only Login and fail2ban

> **Case-Study Addition** (tied to Security+ Ch 11 — Endpoint & OS Hardening): locks down remote administration on your Linux VPS servers using Ed25519 SSH keys, disabled password/root SSH login, and `fail2ban`.

## Why SSH Passwords Get Hammered Within Minutes

Within minutes of booting a public VPS, automated bots scan port 22 and try thousands of username/password guesses (`root/123456`, `admin/admin`). Password-based SSH is an invitation to brute-force attacks.

**SSH key-based authentication** uses an asymmetric key pair (modern default: **Ed25519**, generated with `ssh-keygen -t ed25519`):
- Your **private key** stays on your laptop (protected with a passphrase).
- Your **public key** (`~/.ssh/authorized_keys`) sits on the VPS.
- The server challenges your laptop to sign a random nonce; no password ever crosses the wire.

## Three Safe Steps to Lock Down `/etc/ssh/sshd_config`

1. Copy your public key to the new non-root admin user and **test logging in with the key in a second terminal** while keeping your first session open (so you never lock yourself out!).
2. Set in `/etc/ssh/sshd_config`:
   - `PermitRootLogin no`
   - `PasswordAuthentication no`
   - `PubkeyAuthentication yes`
3. Validate syntax (`sudo sshd -t`) and reload (`sudo systemctl reload ssh`).

## Adding `fail2ban`

**`fail2ban`** watches `/var/log/auth.log` (or systemd journal) and automatically adds a temporary firewall ban for any IP address that triggers too many failed login attempts in a short window — cutting log noise and blocking automated scanners.

<!-- page -->

## Worked Example: Auditing `sshd_config` and Simulating `fail2ban`

Let's write both an `sshd_config` compliance check and a tiny `fail2ban` threshold detector.

```python
REQUIRED_SSH = {
    "PermitRootLogin": "no",
    "PasswordAuthentication": "no",
    "PubkeyAuthentication": "yes",
}

def audit_sshd(config: dict[str, str]) -> list[str]:
    bad = []
    for key, want in REQUIRED_SSH.items():
        if config.get(key, "").lower() != want:
            bad.append(key)
    return sorted(bad)

def ips_to_ban(failed_ips: list[str], maxretry: int = 5) -> list[str]:
    counts: dict[str, int] = {}
    for ip in failed_ips:
        counts[ip] = counts.get(ip, 0) + 1
    return sorted(ip for ip, n in counts.items() if n >= maxretry)

cfg = {"PermitRootLogin": "yes", "PasswordAuthentication": "no", "PubkeyAuthentication": "yes"}
logs = ["198.51.100.9"] * 6 + ["203.0.113.4"] * 2

print("sshd_failures:", audit_sshd(cfg))
print("banned_ips:", ips_to_ban(logs, maxretry=5))
```

Output:
```text
sshd_failures: ['PermitRootLogin']
banned_ips: ['198.51.100.9']
```

**Trace:** `cfg` still has `PermitRootLogin: yes`, so `audit_sshd` flags it. In `logs`, `198.51.100.9` hit 6 failures (`>= 5`) and gets banned, while `203.0.113.4` only had 2 failures and stays unbanned.

<!-- page -->

## Avoiding Self-Lockout

Watch out: **Never reload `sshd` with `PasswordAuthentication no` before confirming your key login works in a brand-new terminal window.** Keep your current SSH session open while testing the new connection; if anything is misconfigured, you can fix it immediately from the open session.

## Key Points
- Use **Ed25519 SSH keys** with a passphrase instead of passwords.
- Set `PermitRootLogin no`, `PasswordAuthentication no`, `PubkeyAuthentication yes`, and test with `sshd -t` before reloading.
- Always verify key login in a second terminal before closing your original session.
- Run **`fail2ban`** to automatically ban repeat brute-force IPs.