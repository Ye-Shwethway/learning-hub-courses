# Token Links and Rate Limits

## Explain

Staff web forms solve a real problem: hospital staff should not need accounts and passwords to submit a Form-31 or a budget request from a phone. The usual answer is a token link — a URL containing a long random secret, shared in the staff group. Whoever holds the link can open the form. That makes the token a password, and it must be generated like one: from a cryptographic random source (`secrets` in Python), long enough that guessing is hopeless — 32 bytes, roughly 43 URL-safe characters, is a sane floor. Sequential IDs, timestamps, or short codes are guessable, and an attacker who guesses one valid link owns the form.

Tokens also leak: they sit in chat history, browser history, and server logs. So scope them — one token per form or purpose, revocable when staff change, and never reused as an admin credential. Compare submitted tokens with `hmac.compare_digest`, which takes constant time, instead of `==`, which can leak how many leading characters matched through timing.

Rate limits are the second wall. Even an unguessable token endpoint will be probed, and a form endpoint will eventually be spammed or hammered by a stuck retry loop. Limit requests per token and per IP: for example a handful of submissions per minute, then HTTP 429 Too Many Requests with a polite retry message. Separate GET and POST limits matter — loading the form is cheap and frequent; submitting writes data and triggers polls and files, so POST gets the stricter budget. A 429 is not an error to hide; it is the system politely refusing abuse while staying up for real staff.

<!-- page -->

## Example

```python
import secrets, hmac

token = secrets.token_urlsafe(32)
print(len(token) >= 40)

def token_ok(submitted, expected):
    return hmac.compare_digest(submitted, expected)

print(token_ok(token, token))
print(token_ok("guessed", token))
```

## Trace

`secrets.token_urlsafe(32)` draws 32 random bytes from the operating system's cryptographic source and encodes them URL-safely, giving a string of at least 40 characters — guessing it is not a practical attack. `token_ok` then compares in constant time: the real token returns True, the guess returns False, and both comparisons take the same time regardless of how many characters matched. Contrast a form link ending in `?id=1042`: the next valid link is `1043`, and no rate limit fully saves a secret that can be counted to.

<!-- page -->

## Watch out

- Never derive tokens from timestamps, phone numbers or record IDs — all are guessable or enumerable.
- A token in a URL lands in logs and chat history; scope it narrowly and be able to revoke it.
- Rate-limit POST more strictly than GET; submissions create data, polls and files.
- Return 429 with a clear retry message instead of silently dropping requests — staff must know to wait, not resubmit blindly.

## Key Points

- A token link is a password: generate it with `secrets`, at least 32 random bytes.
- Scope and revoke tokens per form; never reuse them as admin credentials.
- Compare tokens with `hmac.compare_digest` to avoid timing leaks.
- Rate-limit per token and IP, POST stricter than GET, answering 429 when exceeded.
