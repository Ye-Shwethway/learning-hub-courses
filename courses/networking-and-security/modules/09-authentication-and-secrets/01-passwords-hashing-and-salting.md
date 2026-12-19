# Password Hashing, Salting, and PBKDF2

Never store user passwords in **plaintext** (if your database leaks, every staff account is instantly compromised). Instead, store a **one-way cryptographic password hash**:
- **Hashing is NOT encryption:** Encryption is *two-way* (anyone with the key can decrypt). Hashing is *one-way* — to check a login, you re-hash the submitted password and compare digests with `hmac.compare_digest`.
- **Random per-user salt (`secrets.token_bytes(16)`):** Mixed into each user's hash so two users with the same password get completely different stored hashes (defeating precomputed rainbow tables!).
- **Slow key-derivation function (`hashlib.pbkdf2_hmac`):** Repeats SHA-256 **hundreds of thousands of times** (`iterations = 200_000`) so an attacker's GPU cannot brute-force billions of guesses per second!

<!-- page -->

## Complete Worked Example: Computing & Verifying a Salted PBKDF2 Hash

```python
import hashlib
import hmac
import secrets

def hash_password(password, iterations=200_000):
    salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${dk.hex()}"

def verify_password(password, stored):
    _, iters_s, salt_hex, dk_hex = stored.split("$")
    cand = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), int(iters_s))
    return hmac.compare_digest(cand.hex(), dk_hex)

record = hash_password("Correct-Horse-42!", iterations=10_000)
print(record[:40] + "...")
print("right pw:", verify_password("Correct-Horse-42!", record))  # True
print("wrong pw:", verify_password("Wrong-Password", record))     # False
```

<!-- page -->

## Why Plain SHA-256 Is the Wrong Tool for Passwords

**Watch out:**
- **Hashing passwords with plain `hashlib.sha256(pw.encode()).hexdigest()`:** SHA-256 was engineered to be **as fast as possible**! A single consumer GPU can test **over 10 billion plain SHA-256 guesses per second**, cracking weak passwords in seconds. Always use a **slow, salted** password hash (`pbkdf2_hmac`, `scrypt`, `bcrypt`, or `Argon2`) — never bare SHA-256 or MD5!

## Key Points
- Hashing is one-way (not encryption); never store plaintext passwords.
- Always combine a unique random **salt** (`secrets.token_bytes(16)`) with a **slow** KDF (`hashlib.pbkdf2_hmac`) and verify with `hmac.compare_digest`.
