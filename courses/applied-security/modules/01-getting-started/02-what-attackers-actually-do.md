# What Attackers Actually Do

## Explain: nobody is targeting you personally — at first

Most attacks on a small VPS are **automated and indiscriminate**. Within minutes of a server getting a public IP, scanners probe its ports, fingerprint services, and try known exploits and default or leaked credentials. This is not because you are famous; it is because scanning the whole IPv4 internet is cheap. Tools in the ARTEX / masscan family can sweep enormous address ranges at very high packet rates, so "my server is obscure" buys almost no time.

**Credential stuffing** is the login version: attackers replay username/password pairs leaked from other breaches against SSH, web panels, and cloud logins. If a password was ever reused, assume it is in a list somewhere.

<!-- page -->

## Example: spotting stuffing in a login log

```python
attempts = [("root", False), ("admin", False), ("root", False),
            ("deco", True), ("root", False), ("admin", False)]

def failures_by_user(attempts):
    counts = {}
    for user, ok in attempts:
        if not ok:
            counts[user] = counts.get(user, 0) + 1
    return counts

print(failures_by_user(attempts))  # {'root': 3, 'admin': 2}
```

## Trace

The loop walks each attempt. Three failed `root` logins increment `counts["root"]` to 3; two failed `admin` logins reach 2. Your real successful login as `deco` is skipped because `ok` is `True`. The shape is the tell: repeated failures against generic names (`root`, `admin`, `ubuntu`, `test`) that you never use is automated probing, not a person who knows you.

<!-- page -->

## Explain: mundane flaws beat exotic exploits

Real compromises usually chain boring mistakes: password SSH left enabled, a `.env` file readable by everyone or committed to Git, an unpatched service, a form that trusts submitted fields, a bot token pasted into a prompt or repo. Attackers do not need a zero-day when a known flaw plus a leaked password will do. Speed matters too: automated exploitation of a newly disclosed flaw often begins within hours, which is why patching cadence (Module 2) is a security control, not housekeeping.

Watch out: a quiet log does not prove safety. If logging is off, rotated away, or never read, attacks are invisible rather than absent. And a single success hidden among thousands of failures is exactly what stuffing hopes for — always check *successful* logins you do not recognise, not just failure counts.

<!-- page -->

## Key Points

- Scanning is automated, indiscriminate, and fast — obscurity is not a defence.
- Credential stuffing replays leaked passwords; reuse anywhere means risk everywhere.
- Generic usernames with many failures = bots probing, not a targeted human.
- Most breaches chain mundane flaws: passwords, leaked secrets, missing patches.
- Check unrecognised *successful* logins; silence may mean no logging, not no attacks.
