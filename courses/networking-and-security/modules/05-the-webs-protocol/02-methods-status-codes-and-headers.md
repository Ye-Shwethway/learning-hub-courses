# HTTP Methods, Status Codes, and Headers

HTTP **methods** state intent:
- **`GET`** — read only (safe, cacheable).
- **`POST`** — create a resource or submit an action.
- **`PUT`** / **`DELETE`** — replace or remove a resource (**idempotent**: repeating it produces the same final state).

Every response starts with a 3-digit **status code**:
- **`2xx` (Success):** `200 OK`, `201 Created`, `204 No Content`.
- **`3xx` (Redirect):** `301 Moved Permanently`, `302 Found`.
- **`4xx` (Client Error):** `400 Bad Request`, **`401 Unauthorized`** (not logged in!), **`403 Forbidden`** (logged in, but no permission!), `404 Not Found`.
- **`5xx` (Server Error):** `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable`.

<!-- page -->

## Complete Worked Example: Building an HTTP Response

```python
def build_response(status_code, reason, body, content_type="text/plain"):
    encoded = body.encode("utf-8")
    return (
        f"HTTP/1.1 {status_code} {reason}\r\n"
        f"Content-Type: {content_type}\r\n"
        f"Content-Length: {len(encoded)}\r\n\r\n"
        f"{body}"
    )

print(repr(build_response(200, "OK", "healthy")))
```

<!-- page -->

## `401` vs `403` & `GET` Mutation Traps

**Watch out:**
- **Confusing `401` with `403`:** `401` means *"Who are you? Please authenticate."* `403` means *"I know who you are, and you are NOT allowed to see this patient chart."*
- **Deleting data via `GET /delete?id=5`:** Prefetchers, link scanners, and browser history replay `GET` URLs automatically — state-changing actions must NEVER use `GET`!

## Key Points
- `2xx` = success, `3xx` = redirect, `4xx` = client mistake (`401` auth vs `403` permission), `5xx` = server crash/upstream failure.
- HTTP header names are case-insensitive (`Content-Type` == `content-type`).
