# SSH: Key-Only Access

## Explain: why keys beat passwords

SSH password login invites credential stuffing against every account, forever, at internet speed. **Key authentication** replaces the shared secret you type with a key pair: the private key stays on your device, the public key sits in `~/.ssh/authorized_keys` on the server, and login proves possession without sending a guessable secret. A 256-bit Ed25519 key cannot be brute-forced by a botnet.

Hardening SSH means editing `/etc/ssh/sshd_config` (or a drop-in under `sshd_config.d/`) to set `PasswordAuthentication no`, `PubkeyAuthentication yes`, and usually `PermitRootLogin prohibit-password` or `no`, then reloading the service. Add `fail2ban` to slow probing, but treat it as a seatbelt, not the lock.

<!-- page -->

## Example: parsing sshd_config like the daemon does

```python
config_text = '''
# comment line
PasswordAuthentication yes
PubkeyAuthentication yes
PasswordAuthentication no
'''

def parse_config(text):
    result = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, value = line.split(None, 1)
        result[key] = value.strip().lower()
    return result

print(parse_config(config_text))
# {'PasswordAuthentication': 'no', 'PubkeyAuthentication': 'yes'}
```

## Trace

The blank line and comment are skipped. `PasswordAuthentication yes` is stored first, then `PubkeyAuthentication yes`, then the second `PasswordAuthentication no` **overwrites** the first — last value wins in this simplified model, so the printed result shows `no`. Real sshd is subtler: for most keywords the *first* obtained value wins, and drop-in files are read in lexical order. That is why you verify with `sshd -T`, which prints the effective configuration, instead of eyeballing one file.

<!-- page -->

## Explain: the safe change sequence

Never lock yourself out: (1) add your public key and prove a **fresh** key login works in a second terminal while keeping the first session open; (2) edit the config; (3) run `sshd -t` to syntax-check; (4) reload, not restart blindly; (5) open another fresh login and confirm password login is refused; (6) check `sshd -T | grep -i password`. Keep the original session until step 5 passes — it is your rescue line.

Watch out: cloud images and `sshd_config.d/` drop-ins (for example `50-cloud-init.conf`) can silently re-enable password auth because they are read first. Editing the main file and seeing your line there proves nothing; `sshd -T` is the truth. Also protect the private key file itself (`chmod 600`) and never copy it to the server or paste it into chats, prompts, or repos.

<!-- page -->

## Key Points

- Key auth removes the guessable secret that credential stuffing needs.
- Set `PasswordAuthentication no`; restrict root login; fail2ban is a supplement.
- Prove a fresh key login *before* disabling passwords; keep a rescue session open.
- Drop-ins can override your edit — verify effective config with `sshd -T`.
- Private keys stay private: `600` permissions, never on the server, never pasted.
