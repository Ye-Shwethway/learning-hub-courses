# Ports, Services, and Reading a Socket Example

An IP address gets a packet to the right **machine**; a **port number (`0–65535`)** delivers it to the right **program** on that machine:
- **Well-known server ports (`0–1023`):** `22` (SSH), `53` (DNS), `80` (HTTP), `443` (HTTPS).
- **Registered ports (`1024–49151`):** `5432` (PostgreSQL), `3306` (MySQL), `8080` (dev HTTP).
- **Ephemeral client ports (`49152–65535`):** temporary source ports your OS picks automatically for outgoing connections.

An `(IP, port)` endpoint is called a **socket**.

<!-- page -->

## Reading Example: A Tiny Localhost Echo Pair (Read Only — Do Not Run in Exercises)

```python
# Server side (conceptual read-only example — listens on 127.0.0.1:9000)
import socket

# with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
#     srv.bind(("127.0.0.1", 9000))
#     srv.listen(1)
#     conn, addr = srv.accept()
#     data = conn.recv(1024)
#     conn.sendall(data)  # echoes bytes back to client

# Client side (connects to 127.0.0.1:9000)
# with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cli:
#     cli.connect(("127.0.0.1", 9000))
#     cli.sendall(b"ping")
#     print(cli.recv(1024))  # b'ping'
print("Endpoint tuple:", ("127.0.0.1", 9000))
```

Notice how the server binds to a fixed port (`9000`) while the client's OS automatically assigns an ephemeral source port (like `54312`).

<!-- page -->

## Port Binding Traps

**Watch out:**
- **Binding a dev server to `0.0.0.0` vs `127.0.0.1`:** Binding to `127.0.0.1` accepts connections **only from the same machine** (safe for local tools). Binding to `0.0.0.0` listens on **every network interface** — exposing an unauthenticated database or admin panel to the entire LAN or internet!

## Key Points
- Ports (`0–65535`) multiplex many services onto one IP address (`22` SSH, `53` DNS, `80` HTTP, `443` HTTPS).
- Bind internal-only services to `127.0.0.1`, not `0.0.0.0`.
