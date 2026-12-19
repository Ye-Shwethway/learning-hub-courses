# Symmetric vs Asymmetric Crypto and HMAC Integrity

Modern secure communication combines three cryptographic primitives:
1. **Symmetric encryption (e.g. AES-GCM):** **one shared secret key** both encrypts and decrypts. Blazingly fast for gigabytes of data — yet how do two strangers agree on that secret key over a public network?
2. **Asymmetric / Public-key cryptography (e.g. RSA, ECDHE):** a mathematically linked **public key** (shared freely) and **private key** (kept strictly secret). Solves key exchange and digital signatures, though much slower than symmetric crypto.
3. **HMAC (Hash-based Message Authentication Code):** combines a secret key with SHA-256 (`hmac.new(key, msg, hashlib.sha256)`) to prove a message was **not tampered with** and came from someone holding the key. Always compare MACs with **`hmac.compare_digest`** (constant-time) instead of `==`!

<!-- page -->

## Complete Worked Example: Signing & Verifying with HMAC-SHA256

```python
import hashlib
import hmac

secret = b"clinic-webhook-key"
payload = b'{"patient_id": 42, "status": "ready"}'
sig = hmac.new(secret, payload, hashlib.sha256).hexdigest()
print(sig[:16])  # deterministic 64-hex-char tag
print("valid?", hmac.compare_digest(sig, hmac.new(secret, payload, hashlib.sha256).hexdigest()))
print("tampered?", hmac.compare_digest(sig, hmac.new(secret, b'{"patient_id": 99}', hashlib.sha256).hexdigest()))
```

<!-- page -->

## Timing-Attack Comparison Trap

**Watch out:**
- **Comparing secret digests with `==` instead of `hmac.compare_digest`:** Normal `==` stops at the *first differing byte*, leaking tiny microsecond timing clues that attackers can statistically exploit over thousands of requests. Always use `hmac.compare_digest(a, b)` for MACs, tokens, and password hashes!

## Key Points
- Symmetric crypto uses one fast shared key; asymmetric crypto uses a public/private key pair for key exchange and signatures.
- HMAC proves both **integrity** (no tampering) and **authenticity** (sender knows the shared key).
- Always compare cryptographic digests with `hmac.compare_digest`.
