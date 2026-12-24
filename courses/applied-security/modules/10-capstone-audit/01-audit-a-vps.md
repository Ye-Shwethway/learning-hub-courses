## Explain

Auditing your own VPS is a checklist walk, not a vibe. Start with **ports**: list what is listening and justify every one — SSH, the bot webhook, maybe a web server; anything unexplained is a finding. Next **SSH**: key-only login, no password authentication, no direct root password, fail2ban or equivalent watching. Then **users**: who has accounts, who has sudo, and does every account still belong to a living purpose? Old test users are doors nobody watches.

Then **Docker**: which containers run, do any run privileged, are images pinned and updated, and are volumes exposing more than the app needs? Then **environment files**: `.env` files hold bot tokens and API keys, so they must be readable only by their owner — mode `600`, never group- or world-readable, never committed to Git. Finally **updates**: operating system and packages patched, automatic security updates considered, and a reboot scheduled if the kernel changed. Record each item as pass, finding, or not checked. 'Not checked' is an honest grade; silently skipping is not.

<!-- page -->

## Example

```python
def audit_vps(open_ports, allowed_ports, env_mode, password_auth):
    findings = []
    for port in sorted(set(open_ports) - set(allowed_ports)):
        findings.append(f"unexpected port {port}")
    if env_mode & 0o077:
        findings.append("env file readable by group/other")
    if password_auth:
        findings.append("ssh password auth enabled")
    return findings

print(audit_vps([22, 443, 6379], [22, 443], 0o644, True))
print(audit_vps([22, 443], [22, 443], 0o600, False))
```

<!-- page -->

## Trace

The first call subtracts allowed ports from open ports and finds 6379, a database port nobody justified, so it records that finding. The env mode `0o644` has group and other read bits set, so `env_mode & 0o077` is non-zero and adds the second finding. Password auth adds the third. The second call is clean on all three checks and returns an empty list. Note the bitmask trick: `0o077` covers every group and other permission bit at once, so one test catches any over-sharing.

## Watch out

Do not audit from memory of how you set the server up months ago — read the live state: listening sockets, sshd config, user list, container list. And do not 'fix' a port by closing it before checking what depends on it; the hospital tunnel or bot may be using it.

<!-- page -->

## Key Points

- Walk the checklist: ports, SSH, users, Docker, env permissions, updates.
- Every listening port and user account needs a living justification.
- `.env` files are owner-only (`600`) and never committed.
- Grade each item pass, finding, or not checked — never silently skip.