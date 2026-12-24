# Updates and File Permissions

## Explain: patching closes doors attackers already know

Most exploited flaws are **known** flaws with published fixes. **Patching** — applying OS and package updates promptly — is therefore one of the highest-value controls you own. Enable automatic security updates where the risk of a surprise restart is acceptable, and still review manually: some updates need a **reboot** to take effect (kernel, core libraries), signalled on Debian/Ubuntu by `/var/run/reboot-required`. A patched-but-not-rebooted server is still running the old, vulnerable kernel.

Keep an update rhythm per host and record it: date, what updated, reboot done or pending. "I update sometimes" drifts into never on the host you log into least — usually the second VPS.

<!-- page -->

## Example: permissions decide who can read your secrets

```python
def describe(mode):
    names = ["owner", "group", "others"]
    result = {}
    for name, digit in zip(names, str(mode)):
        d = int(digit)
        result[name] = "".join(
            letter if d & bit else "-"
            for letter, bit in [("r", 4), ("w", 2), ("x", 1)])
    return result

print(describe(600))  # {'owner': 'rw-', 'group': '---', 'others': '---'}
print(describe(644))  # {'owner': 'rw-', 'group': 'r--', 'others': 'r--'}
```

## Trace

Each octal digit encodes read=4, write=2, execute=1 for owner, group, others. For `600`, the owner digit 6 = 4+2 gives `rw-`, and both other digits are 0, giving `---`: only you can read the file. For `644`, group and others get 4 = read. So a `.env` holding a bot token at `644` is readable by *every local user and service* — one compromised low-privilege service reads your secrets. Secrets belong at `600`; directories holding them at `700`.

<!-- page -->

## Explain: umask, defaults, and drift

New files get permissions from the creating process masked by **umask** (commonly `022`, producing `644` files). That default is fine for documents and wrong for secrets, so set secret files explicitly after creation and re-check after restores, copies, and deploys — copying often resets modes. The same drift hits updates: a package may restore a default config, so re-verify key settings after major upgrades.

Watch out: `chmod 777` is never a fix; it is surrender with extra steps — it makes the file writable by everyone, so any local account can modify your code or config. If a service "needs" wide permissions, the real fix is correct ownership (`chown` to the service user) plus narrow modes. Also remember permissions do not protect a secret committed to Git or pasted into a prompt; once copied out, rotating the secret is the only remedy.

<!-- page -->

## Key Points

- Known flaws with published fixes drive most exploitation — patch promptly.
- Check `/var/run/reboot-required`; un-rebooted kernel updates do not protect you.
- Secrets at `600` (dirs `700`); `644` lets every local user read them.
- Umask defaults suit documents, not secrets — set modes explicitly, re-check after copies.
- `chmod 777` is never the fix; correct ownership plus narrow modes is.
