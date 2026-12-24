# Fail2ban and Brute Force

## Explain

Any SSH port facing the internet is scanned within minutes, and password guessing starts soon after. **Fail2ban** watches authentication logs; when one address fails too many times too quickly, it adds a temporary firewall ban for that address. Its unit of configuration is a **jail**: one service, one log, and three numbers — `maxretry` (failures allowed), `findtime` (the window they must occur in), and `bantime` (how long the ban lasts).

A typical SSH jail: 5 failures within 10 minutes earns a 1-hour ban. `fail2ban-client status sshd` shows currently banned addresses; the log at `/var/log/fail2ban.log` records each ban and unban.

Fail2ban is one layer, not the wall itself. The strong layer is **key-only SSH**: `PasswordAuthentication no` means guessing is mathematically pointless. Fail2ban then does a second job — cutting log noise and slowing scanners that probe other services. Layers multiply: key-only login removes the prize, fail2ban removes the persistence, and the firewall limits who can knock at all.

<!-- page -->

## Example

```python
attempts = [0, 60, 120, 180, 240]  # failure times, seconds
maxretry, findtime, now = 5, 600, 300
recent = [t for t in attempts if now - findtime < t <= now]
print("recent failures:", len(recent))
print("ban:", len(recent) >= maxretry)
```

Output:

```text
recent failures: 5
ban: True
```

<!-- page -->

## Trace

Five failures land at 60-second intervals. At `now = 300`, the window is the last 600 seconds, so all five count: `recent` has length 5, which meets `maxretry`, and the address is banned. Had the failures been spread over an hour, early ones would fall outside the window and no ban would trigger — that is exactly how `findtime` separates a brute-force burst from a nurse mistyping a password twice a day.

## Watch out

- **Banning yourself:** hospital staff behind one shared public address share one ban. Whitelist trusted addresses with `ignoreip`, and keep a second way in.
- **Fail2ban reading the wrong log** silently protects nothing. After setup, deliberately fail a login and confirm the jail counts it.
- **Bantime too short** lets a patient attacker resume quickly; too long punishes shared addresses. Hours, not minutes, is a sane start.
- **It does not fix weak passwords.** If password login stays on, fail2ban only slows the guessing. Turn passwords off.

<!-- page -->

## Key Points

- A jail = service + log + maxretry/findtime/bantime; verify it counts real failures.
- Key-only SSH is the primary defence; fail2ban is the noise-and-persistence layer on top.
- Whitelist trusted shared addresses so staff do not ban each other.
- Read `fail2ban-client status` and the ban log — silence can mean broken, not safe.
