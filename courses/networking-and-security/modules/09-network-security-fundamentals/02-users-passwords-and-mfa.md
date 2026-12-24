# Securing Users: AuthN vs AuthZ, Passwords, and MFA

Two words that sound alike mean completely different things in security:
- **Authentication (AuthN):** proving *who you are* (logging in with a password + MFA).
- **Authorization (AuthZ):** checking *what you are allowed to do* once logged in (e.g., a receptionist can schedule appointments, but cannot delete the database).

Together with **Accounting** (logging who did what and when), they form the **AAA** model.

For strong authentication:
- **Long, unique passphrases** stored in a password manager (never reuse one password across sites!).
- **MFA (Multifactor Authentication):** combines at least two different factors — something you **know** (password), something you **have** (authenticator app / hardware key), or something you **are** (fingerprint).
- **Password storage:** servers must **never** store passwords in plaintext — and must use a **slow, salted password hash** like PBKDF2, bcrypt, or Argon2 (not plain fast SHA-256!).

## Worked Example: Salted PBKDF2 Password Hashing and Verification

```python
import hashlib
import hmac
import secrets

def hash_password(password: str) -> tuple[bytes, bytes]:
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt, digest

def verify_password(password: str, salt: bytes, expected: bytes) -> bool:
    candidate = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return hmac.compare_digest(candidate, expected)

salt, digest = hash_password("correct-horse-battery-staple")
print("right password:", verify_password("correct-horse-battery-staple", salt, digest))
print("wrong password:", verify_password("password123", salt, digest))
```

**Exact output:**
```text
right password: True
wrong password: False
```

**Trace:**
1. `secrets.token_bytes(16)` generates a unique random 16-byte **salt** so two users with the same password get completely different hashes.
2. `hashlib.pbkdf2_hmac` stretches the hash over 100,000 iterations, making offline brute-force cracking slow.
3. `hmac.compare_digest` checks the digest in constant time to prevent timing side-channel leaks.

<!-- page -->

## Hashing Is Not Encryption — and Fast SHA-256 Is Wrong for Passwords

> **Watch out:** **Hashing is one-way** (you cannot decrypt a hash back into the password), whereas **encryption is two-way** (reversible with a key). Never store passwords in plaintext, and never hash passwords with plain fast `SHA-256`: a modern GPU can test billions of plain SHA-256 guesses per second! Always use a salted slow hash (`pbkdf2_hmac`, `scrypt`, `argon2`).

<!-- page -->

## Key Points

- **Authentication** proves *who* you are; **Authorization** decides *what* you may access; **Accounting** logs actions (**AAA**).
- **MFA** requires two distinct factor types (know + have/are), stopping stolen-password takeovers cold.
- Store passwords using a **salted slow hash** (PBKDF2/Argon2) and verify with `hmac.compare_digest`.
