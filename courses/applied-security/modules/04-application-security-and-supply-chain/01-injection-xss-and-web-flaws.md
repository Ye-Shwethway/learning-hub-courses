# Injection, XSS, and Broken Auth/AuthZ in Web Apps

Even a perfectly firewalled VPS can be compromised through **port 443** if the web application itself has code flaws! *Security+ Ch 6* highlights the top web vulnerabilities (matching the OWASP Top 10):
- **SQL Injection (SQLi):** gluing untrusted user input directly into a SQL string (`"SELECT * FROM users WHERE name = '" + user + "'"`). An attacker enters `' OR '1'='1` and dumps the whole table! **Fix:** always use **parameterized queries** (`?` placeholders).
- **Cross-Site Scripting (XSS):** rendering unsanitized user text straight into HTML so `<script>...</script>` runs inside another user's browser and steals their session cookie. **Fix:** HTML-escape all output (`html.escape`).
- **Broken Access Control (IDOR):** changing `/records/101` to `/records/102` and viewing another user's data because the server forgot to verify ownership on every request.

## Worked Example: Stopping SQL Injection with Parameterized Queries

```python
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (username TEXT, role TEXT)")
conn.execute("INSERT INTO users VALUES ('admin', 'superuser'), ('nurse1', 'staff')")

attacker_input = "' OR '1'='1"
# SAFE parameterized query treats attacker_input strictly as data, never SQL syntax:
rows = conn.execute("SELECT username FROM users WHERE username = ?", (attacker_input,)).fetchall()
print("parameterized result:", rows)
```

**Exact output:**
```text
parameterized result: []
```

**Trace:**
1. The attacker submits `' OR '1'='1` trying to bypass the `WHERE` clause.
2. Because `?` passes the value separately from the SQL command, SQLite looks for a literal username equal to `' OR '1'='1` and safely returns `[]`!

<!-- page -->

## Never Rely on Client-Side Validation Alone

> **Watch out:** Checking form fields in browser JavaScript is nice for UX, **not** for security! An attacker can bypass your browser completely using `curl` or Python and send raw malicious POST requests straight to your server. Every input check, SQL parameterization, and authorization check MUST run on the **server**.

<!-- page -->

## Key Points

- **SQL Injection** is eliminated by **parameterized queries** (`?`), never string concatenation.
- **XSS** is prevented by **HTML-escaping** untrusted output before rendering.
- **Broken Access Control (IDOR)** is prevented by checking *both* login and object ownership on the server for every request.
