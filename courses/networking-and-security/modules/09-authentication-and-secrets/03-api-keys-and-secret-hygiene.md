# API Keys, Environment Variables, and Secret Hygiene

API tokens (GitHub PATs, OpenAI keys, database passwords) are keys to your kingdom. Four iron rules prevent accidental leaks:
1. **Never hardcode secrets in source code or commit `.env` to Git** (add `.env` to `.gitignore`!).
2. **Load secrets from OS secure storage or environment variables** (`os.environ.get("API_KEY")`).
3. **Redact secrets before logging** (print `sk-...9f2a`, never the raw key!).
4. **If a secret ever touches Git history, assume it is compromised:** deleting it in a later commit does **not** erase Git history — **revoke and rotate the key immediately!**

<!-- page -->

## Complete Worked Example: Masking Secrets in Log Lines

```python
import re

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{10,}"),
    re.compile(r"sk-[A-Za-z0-9]{10,}"),
]

def redact_log(line):
    out = line
    for pat in SECRET_PATTERNS:
        out = pat.sub("[REDACTED]", out)
    return out

print(redact_log("Auth failed for token ghp_AbCdEf1234567890 on /sync"))
# Auth failed for token [REDACTED] on /sync
```

<!-- page -->

## Git-History Leak Trap

**Watch out:**
- **Committing a key to GitHub and "fixing" it by deleting the line in a second commit:** Bots monitor public GitHub pushes in real time (often abusing leaked keys within **under 60 seconds**), and the key remains visible forever in the earlier commit SHA! Always revoke and regenerate the secret immediately.

## Key Points
- Keep secrets in OS secure storage or `.env` (listed in `.gitignore`), never in committed code.
- Redact secret patterns (`ghp_...`, `sk-...`) before writing logs.
- Treat any secret ever committed to Git as burned — rotate it immediately.
