# Input Validation, Output Encoding, and App Controls

Two simple habits eliminate most application bugs before they ever ship (*Security+ Ch 6*):
1. **Allowlist input validation:** instead of trying to block every bad character (*denylist*, which attackers always bypass), define strictly what **is** valid — type, length, allowed characters, and numeric range (e.g., age `0..130`, filename matching `^[a-zA-Z0-9_-]+\.pdf$`).
2. **Context-appropriate output encoding:** whenever user-supplied text is rendered into HTML, escape `<`, `>`, `&`, `"`, and `'` using Python's `html.escape(text, quote=True)` so `<script>alert(1)</script>` prints harmlessly as literal text!

Also prevent **path traversal** (`../../etc/passwd`): never join an untrusted filename onto a base folder without verifying the resolved path still stays *inside* the intended base folder!

## Worked Example: HTML Output Encoding and Path-Traversal Defense

```python
import html
from pathlib import Path

unsafe = '<script>alert("xss")</script>'
print("escaped:", html.escape(unsafe, quote=True))

def is_safe_subpath(base: Path, user_filename: str) -> bool:
    base_res = base.resolve()
    target = (base_res / user_filename).resolve()
    return base_res in target.parents

base = Path("/srv/uploads")
print("report.pdf safe?    ", is_safe_subpath(base, "report.pdf"))
print("../../etc/passwd? ", is_safe_subpath(base, "../../etc/passwd"))
```

**Exact output:**
```text
escaped: &lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;
report.pdf safe?     True
../../etc/passwd?  False
```

**Trace:**
1. `html.escape(..., quote=True)` neutralizes every HTML/attribute delimiter so the browser never executes `<script>`.
2. Resolving `(base / "../../etc/passwd").resolve()` escapes outside `/srv/uploads`, so `base_res in target.parents` immediately returns `False`!

<!-- page -->

## Denylists Always Miss Clever Variants

> **Watch out:** Trying to block XSS by writing `text.replace("<script>", "")` is a broken **denylist** — attackers simply send `<SCRIPT>` or `<img src=x onerror=alert(1)>` and sail right past! Always use **allowlists** for input validation and **standard library escaping** (`html.escape`) for output encoding.

<!-- page -->

## Key Points

- Prefer **allowlists** (what IS allowed) over denylists (guessing what is bad) for input validation.
- Always encode untrusted text with `html.escape(..., quote=True)` before placing it in HTML.
- Prevent **path traversal** (`../`) by resolving paths and confirming the target remains inside the base directory.
