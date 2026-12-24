# How the Web Talks: HTTP Requests, Status Codes, Headers

**HTTP (Hypertext Transfer Protocol)** is the plain-text Application-layer language your browser uses to fetch web pages and talk to APIs (over TCP port 80, or port 443 when wrapped in TLS as **HTTPS**).

Every HTTP exchange is a **request** followed by a **response**:
- **Request:** starts with `METHOD /path HTTP/1.1` (such as `GET` to read data or `POST` to submit data), followed by `Key: Value` **headers** (like `Host: clinic.org`), a blank line, and an optional **body**.
- **Response:** starts with `HTTP/1.1 CODE Reason`, followed by headers, a blank line, and the response body.

HTTP **status codes** are grouped by their first digit:
- **`2xx` (Success):** `200 OK`, `201 Created`.
- **`3xx` (Redirect):** `301 Moved Permanently`, `302 Found`.
- **`4xx` (Client Error):** `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`.
- **`5xx` (Server Error):** `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable`.

## Worked Example: Parsing a Raw HTTP Request

```python
raw_req = (
    "POST /api/login HTTP/1.1\r\n"
    "Host: portal.clinic.org\r\n"
    "Content-Type: application/json\r\n"
    "\r\n"
    '{"user":"nurse1"}'
)

head, body = raw_req.split("\r\n\r\n", 1)
lines = head.split("\r\n")
method, path, version = lines[0].split(" ", 2)
headers = dict(line.split(": ", 1) for line in lines[1:])

print(f"method={method} path={path} host={headers['Host']} body={body}")
```

**Exact output:**
```text
method=POST path=/api/login host=portal.clinic.org body={"user":"nurse1"}
```

**Trace:**
1. `\r\n\r\n` separates the HTTP header block from the message body.
2. Line 0 (`POST /api/login HTTP/1.1`) gives the method, path, and protocol version.
3. Remaining lines parse into key-value headers (`Host`, `Content-Type`), leaving the JSON payload intact in `body`.

<!-- page -->

## Plain HTTP Sends Passwords in Clear Text

> **Watch out:** Plain **HTTP (port 80)** transmits headers, cookies, and form bodies as completely **unencrypted plain text**! Anyone sitting on the same Wi-Fi router or ISP link can read `{"user":"nurse1","pass":"..."}` verbatim. Never enter a password or API key on an `http://` page — always require `https://`.

<!-- page -->

## Key Points

- HTTP is a request-response protocol: start line + `Key: Value` headers + blank line (`\r\n\r\n`) + optional body.
- Status code families: `2xx` success, `3xx` redirect, `4xx` client error (`401`/`403`/`404`), `5xx` server error.
- Plain HTTP is unencrypted — sensitive data must always travel over HTTPS.
