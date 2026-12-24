# Users, Sudo, and Least Privilege

## Explain: every account is a door, every privilege is a key

**Least privilege** means each user and service gets exactly the access its job needs and no more. A bot that runs as `root` turns any bot bug into full server takeover; the same bot running as a dedicated `orison-bot` user can only damage its own files. The same logic applies to you: log in as a normal user and use `sudo` for specific admin actions, so a stolen session or a typo does not start with unlimited power.

**Sudoers** rules decide who may run what as whom. The dangerous pattern is `ALL=(ALL) NOPASSWD: ALL` — passwordless, unrestricted root for anyone who compromises that account. Narrow rules (one command, with password) shrink the blast radius.

<!-- page -->

## Example: auditing sudo rules in Python

```python
rules = [
    "deco ALL=(ALL:ALL) ALL",
    "bot ALL=(ALL) NOPASSWD: /usr/bin/systemctl restart orison-bot",
    "deploy ALL=(ALL) NOPASSWD: ALL",
]

def risky(rules):
    flagged = []
    for rule in rules:
        if "NOPASSWD:" in rule and rule.rstrip().endswith("ALL"):
            flagged.append(rule.split()[0])
    return flagged

print(risky(rules))  # ['deploy']
```

## Trace

The first rule has no `NOPASSWD:`, so it is skipped — sudo still asks for a password. The second has `NOPASSWD:` but ends with a specific `systemctl restart` command, so the `endswith("ALL")` test fails and it passes: narrow and intentional. The third is passwordless *and* unrestricted, so `deploy` is flagged. The lesson: judge a rule by the combination — passwordless plus unlimited is the emergency.

<!-- page -->

## Explain: stale users and forgotten keys

Accounts outlive their purpose: a setup user from the hosting image, a helper's login, an old deploy key in `authorized_keys`, a service account for software you removed. Each is a door nobody watches. Audit regularly: list human users (`getent passwd` filtered by shell), list who is in the `sudo` group, and read every `authorized_keys` file, matching each key to a person and device you can name. Remove or lock (`usermod -L`) anything you cannot explain, and rotate keys when a device is replaced.

Watch out: deleting a user but leaving their keys, cron jobs, or sudoers file behind leaves the access half-alive. Check `/etc/sudoers.d/`, user crontabs, and systemd units too. And never share one admin account among people or agents — shared accounts destroy accountability, because logs can no longer say *who* acted.

<!-- page -->

## Key Points

- Least privilege: services run as dedicated non-root users; you sudo deliberately.
- `NOPASSWD: ALL` is passwordless unlimited root — flag and narrow it.
- Audit users, sudo group, `authorized_keys`, sudoers.d, and cron for stale access.
- Every key must match a named person and device, or it goes.
- No shared admin accounts: logs must be able to say who acted.
