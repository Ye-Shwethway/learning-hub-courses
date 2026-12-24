# TLS, Certificates, and What the HTTPS Padlock Means

**HTTPS** is simply HTTP running inside an encrypted **TLS (Transport Layer Security)** tunnel (usually TCP port 443). TLS gives you three guarantees in transit:
1. **Encryption:** Wi-Fi eavesdroppers and ISPs only see scrambled ciphertext, not your passwords or page contents.
2. **Integrity:** any tampering with bytes in transit is detected and rejected immediately.
3. **Authentication (Certificates):** before sending data, the server presents a **digital certificate** signed by a trusted **Certificate Authority (CA)** (such as Let's Encrypt) proving that this server genuinely owns the domain `portal.clinic.org`.

Before accepting a certificate, your browser checks:
- Does the certificate's domain match the URL you visited?
- Is today's date inside the certificate's validity window (not expired)?
- Is it signed by a CA trusted by your operating system?

## Worked Example: Checking Certificate Validity and Domain Match

```python
from datetime import date

def verify_cert(cert: dict, requested_host: str, today: date, trusted_cas: set[str]) -> list[str]:
    errors = []
    if cert["issuer"] not in trusted_cas:
        errors.append("untrusted issuer")
    if not (cert["not_before"] <= today <= cert["not_after"]):
        errors.append("expired or not yet valid")
    if requested_host.lower() not in [d.lower() for d in cert["domains"]]:
        errors.append("domain mismatch")
    return errors

good = {"issuer": "LetsEncrypt", "domains": ["clinic.org"], "not_before": date(2026, 1, 1), "not_after": date(2027, 1, 1)}
bad = {"issuer": "SelfSigned", "domains": ["other.org"], "not_before": date(2024, 1, 1), "not_after": date(2025, 1, 1)}
print("good:", verify_cert(good, "clinic.org", date(2026, 6, 1), {"LetsEncrypt"}))
print("bad: ", verify_cert(bad, "clinic.org", date(2026, 6, 1), {"LetsEncrypt"}))
```

**Exact output:**
```text
good: []
bad:  ['untrusted issuer', 'expired or not yet valid', 'domain mismatch']
```

**Trace:**
1. `good` is issued by a trusted CA (`LetsEncrypt`), covers `2026-06-01`, and matches `clinic.org` -> `[]` (no errors).
2. `bad` fails all three checks -> returns all three reasons a browser would show a red warning screen!

<!-- page -->

## What the HTTPS Padlock Does NOT Mean

> **Watch out:** A browser **padlock** (`https://`) ONLY proves your connection to *that domain* is encrypted — it says **nothing** about whether the website owner is honest! Phishing sites like `paypa1-verify.com` get free Let's Encrypt HTTPS certificates in 30 seconds. Always check the **exact domain name** in the address bar, never trust a padlock alone!

<!-- page -->

## Key Points

- **HTTPS = HTTP + TLS**, providing encryption, integrity, and server identity verification in transit.
- Browsers verify three things on a certificate: trusted **CA**, valid **dates**, and matching **domain**.
- A padlock means "encrypted connection to this domain" — **not** "this site is trustworthy."
