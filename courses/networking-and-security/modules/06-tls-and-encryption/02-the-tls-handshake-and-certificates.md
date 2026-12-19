# The TLS Handshake and Certificates

When you visit `https://clinic.example.org`, **TLS 1.3** runs a fast 1-RTT handshake right after TCP connects:
1. **Client → Server (`ClientHello`):** supported cipher suites + client ephemeral key share + SNI hostname (`clinic.example.org`).
2. **Server → Client (`ServerHello` + `Certificate` + `CertificateVerify` + `Finished`):** server's key share (both sides now derive the exact same symmetric session key via ECDHE!), the server's **X.509 certificate** signed by a trusted **Certificate Authority (CA)**, and a signature proving the server holds the certificate's private key.
3. **Client verifies 3 things before trusting the certificate:**
   - Signed by a trusted CA in the OS/browser trust store.
   - Current date falls within `[not_before, not_after]` (not expired!).
   - Requested hostname matches one of the certificate's **SANs** (Subject Alternative Names).
4. **Client → Server (`Finished`)** → encrypted HTTP begins!

<!-- page -->

## Complete Worked Example: Offline Certificate Validation

```python
def validate_cert(cert, hostname, today, trusted_cas):
    if cert["issuer"] not in trusted_cas:
        return (False, "untrusted_ca")
    if not (cert["not_before"] <= today <= cert["not_after"]):
        return (False, "expired")
    if hostname.lower() not in [s.lower() for s in cert["sans"]]:
        return (False, "hostname_mismatch")
    return (True, "ok")

cert = {"issuer": "Let's Encrypt", "not_before": "2026-01-01", "not_after": "2026-04-01", "sans": ["clinic.example.org"]}
print(validate_cert(cert, "clinic.example.org", "2026-02-15", {"Let's Encrypt"}))  # (True, 'ok')
print(validate_cert(cert, "clinic.example.org", "2026-05-01", {"Let's Encrypt"}))  # (False, 'expired')
```

<!-- page -->

## Clicking Through Certificate Warnings Trap

**Watch out:**
- **Clicking "Advanced → Proceed anyway" on a browser TLS warning:** Either the server's certificate expired (fix auto-renewal on your VPS!), the hostname is wrong, or an attacker on the Wi-Fi is intercepting your connection with a fake certificate. Never click through a TLS warning on a login or hospital portal!

## Key Points
- TLS 1.3 negotiates a fresh symmetric key (ECDHE) and proves server identity with a CA-signed certificate.
- Clients validate three things: trusted CA, valid date window, and matching SAN hostname.
