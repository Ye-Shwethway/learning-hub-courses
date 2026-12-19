# What HTTPS Protects — and What the Padlock Does NOT Promise

**HTTPS** encrypts HTTP inside TLS. In transit across Wi-Fi and the internet, HTTPS guarantees three things:
1. **Confidentiality:** eavesdroppers cannot read the URL path (`/patients/42`), headers, cookies, or body.
2. **Integrity:** an ISP or rogue Wi-Fi router cannot silently inject ads or alter a prescription download.
3. **Domain authenticity:** you are genuinely talking to the domain shown in the address bar.

What HTTPS does **NOT** hide or guarantee:
- The **domain name** (via DNS / TLS SNI) and **destination IP** remain visible to the network.
- Once data arrives at the server, HTTPS does **not** protect a hacked server or stop a malicious site from stealing whatever you type!

<!-- page -->

## Complete Worked Example: Detecting Lookalike Phishing Domains

```python
from urllib.parse import urlsplit

def is_official_url(url, official_hosts):
    parts = urlsplit(url)
    return parts.scheme == "https" and parts.hostname is not None and parts.hostname.lower() in official_hosts

official = {"portal.greenwoodclinic.org"}
print(is_official_url("https://portal.greenwoodclinic.org/login", official))  # True
print(is_official_url("https://portal.greenwoodc1inic.org/login", official))  # False (lookalike '1'!)
print(is_official_url("http://portal.greenwoodclinic.org/login", official))   # False (plain http!)
```

<!-- page -->

## The Padlock Illusion Trap

**Watch out:**
- **A browser padlock says NOTHING about whether the site is honest:** Today any attacker can register `greenwoodc1inic-login.com` and get a valid, free Let's Encrypt TLS certificate in 30 seconds — giving their phishing page a gleaming padlock! The padlock only means *"encrypted connection to the domain in the address bar"* — you still must verify the **domain name itself**!

## Key Points
- HTTPS protects confidentiality, integrity, and domain authenticity in transit.
- A padlock does **not** mean a website is trustworthy — phishing sites use HTTPS too!
- Always check both `https://` AND the exact domain name before entering credentials.
