# HTTP Requests and Responses

**HTTP/1.1** is a plain-text request/response protocol riding over TCP. Every HTTP message has three parts separated by `\r\n` (and a blank line `\r\n\r\n` before the body):

```text
GET /patients?ward=A HTTP/1.1        <-- Request line: METHOD PATH VERSION
Host: clinic.local                   <-- Header: Name: Value
Accept: application/json
                                     <-- Blank line separates headers & body
```

The server replies with a status line, headers, blank line, and optional body:

```text
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 13

{"count": 12}
```

<!-- page -->

## Complete Worked Example: Parsing a Raw HTTP Request Offline

```python
from urllib.parse import parse_qs, urlsplit

raw = "GET /patients?ward=A&active=1 HTTP/1.1\r\nHost: clinic.local\r\nAccept: application/json\r\n\r\n"
head, body = raw.split("\r\n\r\n", 1)
lines = head.split("\r\n")
method, target, version = lines[0].split(" ", 2)
headers = {k.strip().lower(): v.strip() for k, v in (ln.split(":", 1) for ln in lines[1:])}
parsed = urlsplit(target)
print(method, parsed.path, parse_qs(parsed.query), headers["host"])
# GET /patients {'ward': ['A'], 'active': ['1']} clinic.local
```

<!-- page -->

## Plaintext HTTP Login Trap

**Watch out:**
- **HTTP vs HTTPS on a login page:** Over plain `http://`, `POST /login` transmits `username=dr_lin&password=MySecret123` in **readable plaintext** across Wi-Fi, switches, routers, and ISPs! Anyone capturing packets on shared hospital or cafe Wi-Fi reads the password verbatim. Never submit credentials or patient data over plain HTTP.

## Key Points
- HTTP messages consist of a start line, `Key: Value` headers, a blank line (`\r\n\r\n`), and an optional body.
- Parse URL paths and query parameters with `urllib.parse.urlsplit` and `parse_qs`.
- Plain HTTP is unencrypted — always use HTTPS for logins and private data.
