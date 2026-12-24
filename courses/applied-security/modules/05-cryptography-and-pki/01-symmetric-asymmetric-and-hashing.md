# Symmetric, Asymmetric, and Hashing

## Three Different Tools

People often say "encrypt it" for every security problem, but modern cryptography relies on three distinct tools, each solving a different part of the CIA triad.

1. **Symmetric encryption** uses **one shared secret key** to both scramble (**encrypt**) readable **plaintext** into unreadable **ciphertext**, and unscramble (**decrypt**) ciphertext back into plaintext. Algorithms like **AES** (Advanced Encryption Standard) are fast and handle gigabytes of disk or backup data easily. The hard part is key distribution: both sides must already hold the same secret key without an attacker seeing it.
2. **Asymmetric encryption** (also called **public-key cryptography**) uses a mathematically linked **key pair**: a **public key** you can share openly and a **private key** you keep secret. Anything encrypted with the public key can only be decrypted by the matching private key. Algorithms like **RSA** and **ECC** (Elliptic Curve Cryptography) solve key sharing, though they are much slower than AES.
3. **Cryptographic hashing** is a **one-way** fingerprint. A **hash function** (such as **SHA-256**) takes any input and produces a fixed-length **digest**. Even a one-character change completely changes the digest, and you cannot reverse a digest back into the original input. Hashing verifies **integrity** — not confidentiality.

<!-- page -->

## Worked Example: Hashing vs. Keyed Integrity

In Python's standard library (`hashlib` and `hmac`), we can see how a plain hash behaves and how an **HMAC** (Hash-based Message Authentication Code) adds a secret key so an attacker cannot forge a matching digest after modifying a file.

```python
import hashlib
import hmac

original = b"invoice:4200"
tampered = b"invoice:9200"

h1 = hashlib.sha256(original).hexdigest()
h2 = hashlib.sha256(tampered).hexdigest()

secret_key = b"shared-webhook-secret"
mac = hmac.new(secret_key, original, hashlib.sha256).hexdigest()
is_valid = hmac.compare_digest(
    mac,
    hmac.new(secret_key, original, hashlib.sha256).hexdigest(),
)

print("sha256_len:", len(h1))
print("hashes_match:", h1 == h2)
print("hmac_valid:", is_valid)
```

Output:
```text
sha256_len: 64
hashes_match: False
hmac_valid: True
```

**Trace:** `hashlib.sha256` turns both byte strings into 64-character hex digests (256 bits). Changing a single digit (`4` to `9`) produces a completely different digest (`hashes_match: False`). For the HMAC, both sides combine the message with `secret_key`; `hmac.compare_digest` checks the two digests in constant time so timing differences do not leak secret bytes.

<!-- page -->

## Choosing the Right Primitive

In real systems, symmetric and asymmetric cryptography work together. A browser and a server use asymmetric cryptography for a brief handshake to agree on a fresh symmetric session key, then switch to fast symmetric encryption (like AES) for the rest of the connection.

Watch out: **Hashing is not encryption.** If someone stores a database field with `SHA-256` and expects to decrypt it later, that is impossible. Conversely, if someone hashes a plain password with a single fast `SHA-256` call (without a unique **salt** and a slow key-stretching function like **PBKDF2**), attackers with GPUs can test billions of guesses per second.

## Key Points
- **Symmetric encryption (AES):** one shared key, very fast, great for bulk data, requires safe key sharing.
- **Asymmetric encryption (RSA/ECC):** public/private key pair, solves key exchange, slower than symmetric.
- **Hashing (SHA-256):** one-way fixed-size digest for integrity; cannot be reversed.
- **HMAC:** combines a hash with a shared secret key to prove both integrity and origin.
- Always compare digests and tokens with `hmac.compare_digest` to avoid timing leaks.