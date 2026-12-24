# Case Study: Staff Forms Server & Supply-Chain Verification

*(Applied Case Study — tied to Security+ Ch 6: Software Assurance & Web Controls)*

Two real-world risks directly touch your own stack:
1. **Your Staff Forms Server:**
   - **Unguessable token links:** if form URLs use sequential IDs (`/form/101`, `/form/102`), anyone can enumerate them! Use cryptographically random tokens (`secrets.token_urlsafe(32)` -> 256 bits of entropy) + **expiration dates**.
   - **Rate limiting:** cap submissions per IP (e.g., max 5 per minute) so a bot cannot flood your database or fill your disk.
2. **Supply-Chain Verification (packages, skills, MCP servers):**
   - Every `pip install`, `npm install`, Docker image, AI skill, or MCP server you add runs **its code with your privileges**!
   - Verify the **exact package name** (beware typosquatting like `reqeusts`), **pin exact versions/hashes** in lockfiles, review permissions before installing any MCP server or agent skill, and never pipe `curl ... | bash` from an unverified URL.

## Worked Example: Generating High-Entropy Form Tokens and Rate-Limiting Submissions

```python
import secrets

def make_form_token() -> str:
    return secrets.token_urlsafe(32)

def check_rate_limit(timestamps: list[float], now: float, window_sec: float = 60.0, max_req: int = 5) -> bool:
    recent = [t for t in timestamps if now - t <= window_sec]
    return len(recent) < max_req

tok = make_form_token()
print("token len >= 40:", len(tok) >= 40)
print("3 recent reqs allowed?", check_rate_limit([10.0, 20.0, 30.0], now=50.0))
print("5 recent reqs allowed?", check_rate_limit([10.0, 20.0, 30.0, 40.0, 45.0], now=50.0))
```

**Exact output:**
```text
token len >= 40: True
3 recent reqs allowed? True
5 recent reqs allowed? False
```

**Trace:**
1. `secrets.token_urlsafe(32)` generates a 256-bit cryptographically secure URL-safe token (~43 characters) that cannot be guessed.
2. `check_rate_limit` counts timestamps inside the last 60 seconds: 3 < 5 (`True`), while 5 < 5 (`False` -> reject with HTTP `429 Too Many Requests`).

<!-- page -->

## Never Use `random` for Security Tokens — Use `secrets`

> **Watch out:** Python's `random` module is **NOT cryptographically secure** — its output can be predicted! Always use `secrets.token_urlsafe(32)` for form links, password resets, and session tokens. And for supply-chain safety, never install unpinned packages or unreviewed third-party agent skills/MCP servers that request broad shell or filesystem access.

<!-- page -->

## Key Points

- Protect staff forms with **high-entropy tokens** (`secrets.token_urlsafe(32)`), **expiration**, and **rate limiting** (`429`).
- Treat every package, Docker image, skill, and MCP server as code you are trusting — verify spelling, pin versions/hashes, and audit permissions before installing.
