# MFA, Cryptographic Tokens, and Session Expiry

**Multi-Factor Authentication (MFA)** requires at least **two different categories** of proof:
1. **Something you know:** password or PIN.
2. **Something you have:** authenticator app (TOTP) or hardware security key.
3. **Something you are:** fingerprint or face biometric.

After login, generate session tokens using Python's **`secrets.token_urlsafe(32)`** (256 bits of cryptographic entropy from the OS) and store an explicit **`expires_at`** timestamp so stolen old sessions automatically expire!

<!-- page -->

## Complete Worked Example: Generating & Expiring Session Tokens

```python
import secrets

sessions = {}

def create_session(user_id, now, ttl_seconds=3600):
    token = secrets.token_urlsafe(32)
    sessions[token] = {"user_id": user_id, "expires_at": now + ttl_seconds}
    return token

def active_user(token, now):
    rec = sessions.get(token)
    if rec and now < rec["expires_at"]:
        return rec["user_id"]
    return None

tok = create_session("dr_lin", now=1000, ttl_seconds=1800)
print(len(tok) >= 40, active_user(tok, 1500), active_user(tok, 3000))
# True dr_lin None
```

<!-- page -->

## `random` vs `secrets` Trap

**Watch out:**
- **Generating session tokens with `import random`:** Python's `random` module uses Mersenne Twister — a predictable pseudo-random generator designed for simulations, **NOT** security! An attacker who observes outputs can predict future tokens. Always use **`secrets`** (`secrets.token_urlsafe`, `secrets.token_hex`) for tokens, salts, and reset links.

## Key Points
- True MFA combines two distinct factor categories (e.g. password + authenticator app), stopping phished passwords alone.
- Generate tokens exclusively with `secrets.token_urlsafe(32)` — never `random`.
- Enforce session expiration (`now < expires_at`) and allow explicit logout/revocation.
