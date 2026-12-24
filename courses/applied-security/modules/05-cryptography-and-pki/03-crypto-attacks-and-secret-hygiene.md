# Crypto Attacks, Password Hashing, and Secret Hygiene

## Why Good Math Still Fails in Practice

Attackers rarely break AES-256 directly. Instead, they attack weak implementations and careless secret handling:
- **Deprecated algorithms:** **MD5** and **SHA-1** have known collisions (two different inputs producing the same hash) and must not be used for security.
- **Unsalted or fast password hashes:** if two users share a password and you store `SHA-256(password)`, they get identical hashes. An attacker can use precomputed **rainbow tables** or brute-force billions of guesses per second.
- **Proper password storage:** combine each password with a unique random **salt** (at least 16 random bytes) and run a deliberately slow **key stretching** function such as **PBKDF2**, **bcrypt**, or **Argon2**.
- **Leaked secrets in source code:** committing an API key, bot token, or private key to a Git repository — even if you delete it in the next commit — leaves it in Git history forever.

<!-- page -->

## Worked Example: Salted PBKDF2 Password Verification

Python's `hashlib.pbkdf2_hmac` and `secrets.token_bytes` let us store and verify passwords without any third-party package.

```python
import hashlib
import hmac
import secrets

def hash_password(password: str, iterations: int = 100_000) -> str:
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${dk.hex()}"

def verify_password(password: str, stored: str) -> bool:
    _, iter_s, salt_hex, dk_hex = stored.split("$")
    salt = bytes.fromhex(salt_hex)
    expected = bytes.fromhex(dk_hex)
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, int(iter_s))
    return hmac.compare_digest(candidate, expected)

record_a = hash_password("correct-horse", iterations=10_000)
record_b = hash_password("correct-horse", iterations=10_000)

print("same_password_different_records:", record_a != record_b)
print("verify_right:", verify_password("correct-horse", record_a))
print("verify_wrong:", verify_password("wrong-horse", record_a))
```

Output:
```text
same_password_different_records: True
verify_right: True
verify_wrong: False
```

**Trace:** Even though `record_a` and `record_b` hash the exact same password, each gets a fresh 16-byte random salt from `secrets.token_bytes(16)`, so their stored strings are completely different (`True`). During verification, we parse the iteration count and salt out of the stored string, recompute the derived key, and compare bytes with `hmac.compare_digest`.

<!-- page -->

## Secret Hygiene Rules for Your Own Projects

1. Store secrets in platform secret storage (like Windows **DPAPI** / Credential Manager) or a server-only `.env` file with owner-only file permissions, never inside code or chat logs.
2. Add `.env` and key files (`*.pem`, `*.key`) to `.gitignore` before the first commit.
3. If a secret is ever exposed in a commit, log, or screenshot, **rotate (revoke and replace) it immediately** — deleting the file is not enough.

Watch out: **Never use Python's `random` module for tokens, salts, or passwords.** `random` is predictable and meant for games and simulations. Always use the `secrets` module for anything security-related.

## Key Points
- Never use MD5, SHA-1, or plain unsalted SHA-256 for passwords.
- Password hashing requires a unique random **salt** (`secrets.token_bytes`) + a slow stretching function (**PBKDF2**, **bcrypt**, or **Argon2**).
- Secrets belong in `.env` (gitignored, owner-only permissions) or OS secret storage — never in Git commits.
- A leaked secret must be rotated immediately; removing it from the latest commit leaves it in history.