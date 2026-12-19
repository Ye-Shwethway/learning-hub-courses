# Cookies, Sessions, and Cookie Security Flags

HTTP is **stateless** — each request arrives with no memory of the previous one. Web apps keep you logged in by storing a random **session ID** in a browser **cookie** via the `Set-Cookie` response header; the browser automatically sends that cookie back on every subsequent request via `Cookie: sid=...`.

Every session cookie MUST carry three protective attributes:
- **`HttpOnly`** — hides the cookie from JavaScript (`document.cookie`), stopping XSS scripts from stealing it.
- **`Secure`** — sends the cookie **only** over HTTPS, never plain HTTP.
- **`SameSite=Lax`** (or `Strict`) — blocks third-party sites from triggering authenticated cross-site requests (CSRF).

<!-- page -->

## Complete Worked Example: Parsing `Set-Cookie` with `http.cookies`

```python
from http.cookies import SimpleCookie

hdr = "sid=abc123; Path=/; HttpOnly; Secure; SameSite=Lax"
c = SimpleCookie()
c.load(hdr)
m = c["sid"]
print(m.value, bool(m["httponly"]), bool(m["secure"]), m["samesite"])
# abc123 True True Lax
```

<!-- page -->

## Storing User Roles in Plain Cookies Trap

**Watch out:**
- **Storing `role=admin` directly in a plain cookie:** Any user can open DevTools and edit `role=staff` to `role=admin` in 2 seconds! A cookie should hold only an **opaque, unpredictable random session token** (or a cryptographically signed token) whose role is looked up server-side.

## Key Points
- Session cookies bridge stateless HTTP by sending a random session ID on each request.
- Always set `HttpOnly`, `Secure`, and `SameSite=Lax|Strict` on session cookies.
- Never trust client-editable cookie values like `is_admin=true` without server-side verification.
