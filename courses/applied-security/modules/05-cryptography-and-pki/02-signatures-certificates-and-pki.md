# Digital Signatures, Certificates, and PKI

## Proving Who Sent It: Digital Signatures

Asymmetric key pairs do a second job besides encryption: **digital signatures**. To sign a file or software release, the author hashes the file and signs the hash with their **private key**. Anyone can verify the signature using the author's **public key**.

A valid digital signature gives you three guarantees at once:
- **Integrity:** if even one byte of the file changed after signing, verification fails.
- **Authentication:** only the holder of the matching private key could have created that signature.
- **Non-repudiation:** the signer cannot credibly claim they did not sign it (assuming their private key was not stolen).

## Certificates and PKI

There is still a trust question: how do you know a public key claiming to belong to `forms.example.com` really belongs to that server and not an attacker?

**PKI** (**Public Key Infrastructure**) answers this with **digital certificates** (standard format **X.509**). A certificate binds an identity (like a domain name) to a public key, along with a validity window (`not_before` to `not_after`), and is digitally signed by a trusted third party called a **Certificate Authority (CA)**. Your operating system ships with a built-in list of trusted **root CAs**.

<!-- page -->

## Worked Example: Checking a Certificate's Chain and Expiry

When a client connects to an HTTPS server, it checks three things: the hostname matches the certificate's **SAN** (Subject Alternative Name), the current date is inside the validity window, and the certificate's issuer is trusted (and not listed as **revoked**). Let's simulate that verification logic offline.

```python
def verify_cert(cert: dict, hostname: str, today: str, trusted_cas: set, revoked_serials: set) -> list[str]:
    errors = []
    if hostname not in cert["san"]:
        errors.append("hostname_mismatch")
    if not (cert["not_before"] <= today <= cert["not_after"]):
        errors.append("expired_or_not_yet_valid")
    if cert["issuer"] not in trusted_cas:
        errors.append("untrusted_issuer")
    if cert["serial"] in revoked_serials:
        errors.append("revoked")
    return errors

sample_cert = {
    "serial": "A1B2",
    "san": ["forms.example.org"],
    "issuer": "Let's Encrypt R10",
    "not_before": "2026-01-01",
    "not_after": "2026-04-01",
}

print("good:", verify_cert(sample_cert, "forms.example.org", "2026-02-15", {"Let's Encrypt R10"}, set()))
print("late:", verify_cert(sample_cert, "forms.example.org", "2026-05-01", {"Let's Encrypt R10"}, set()))
```

Output:
```text
good: []
late: ['expired_or_not_yet_valid']
```

**Trace:** On `2026-02-15`, all four checks pass, returning an empty error list `[]`. On `2026-05-01`, the date is past `not_after`, so `verify_cert` flags `expired_or_not_yet_valid`. Real browsers also check revocation lists (**CRL** or **OCSP**) in case a private key was stolen before expiry.

<!-- page -->

## Watch Out for Self-Signed and Warning-Click Habits

Watch out: **A green padlock only proves the connection is encrypted to the domain in the address bar — it does not prove the site is honest.** Phishing domains get free, valid CA certificates in seconds. Conversely, clicking "Proceed anyway" on a browser certificate warning on a public Wi-Fi network throws away the exact check that detects an on-path attacker substituting a fake certificate.

## Key Points
- **Digital signature:** signed with the sender's private key, verified with their public key; proves integrity, authentication, and non-repudiation.
- **X.509 certificate:** binds a domain/identity to a public key, signed by a **Certificate Authority (CA)**.
- **Certificate checks:** hostname (SAN) match, valid date range, trusted issuer chain, and not revoked (CRL/OCSP).
- Never train staff or yourself to click through certificate warnings on production services; fix the certificate (e.g., auto-renew with Let's Encrypt).