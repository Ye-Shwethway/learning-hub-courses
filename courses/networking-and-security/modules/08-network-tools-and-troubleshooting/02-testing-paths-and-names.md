# Path & Name Tools: `ping`, `tracert`, `nslookup`

Once you know your own host settings, three universal tools test the path to a remote server:
- **`ping <host>`:** sends **ICMP Echo Request** packets and measures **RTT (Round-Trip Time)** in milliseconds plus **packet loss**. If `ping 8.8.8.8` succeeds while `ping google.com` fails, your network path works — **DNS** is broken!
- **`tracert` (Windows) / `traceroute` (Linux/macOS):** sends packets with increasing **TTL (Time To Live)** (`1, 2, 3...`). Each router decrements TTL by 1 and sends back "Time Exceeded" when TTL hits 0, revealing every router hop along the path and exactly where packets stop!
- **`nslookup` / `dig`:** queries DNS servers directly to inspect `A`, `AAAA`, `CNAME`, `MX`, and `TXT` records.

## Worked Example: Diagnosing Latency and Packet Loss from `ping` Samples

```python
def summarize_ping(rtts_ms: list[float | None]) -> dict:
    sent = len(rtts_ms)
    received = [r for r in rtts_ms if r is not None]
    loss_pct = round(((sent - len(received)) / sent) * 100, 1) if sent else 0.0
    avg_ms = round(sum(received) / len(received), 1) if received else None
    return {"sent": sent, "received": len(received), "loss_pct": loss_pct, "avg_ms": avg_ms}

print(summarize_ping([12.4, None, 14.6, 13.0]))
```

**Exact output:**
```text
{'sent': 4, 'received': 3, 'loss_pct': 25.0, 'avg_ms': 13.3}
```

**Trace:**
1. Out of 4 pings sent, 1 timed out (`None`) and 3 returned (`12.4`, `14.6`, `13.0` ms).
2. Packet loss is `(4 - 3) / 4 * 100 = 25.0%`, and average RTT of received replies is `(12.4 + 14.6 + 13.0) / 3 = 13.3` ms.

<!-- page -->

## When `ping` Times Out Even Though the Site Works

> **Watch out:** Many cloud servers and firewalls intentionally block **ICMP** (`ping`)! A `Request timed out` from `ping` does **not** always mean the server is dead — it may simply drop ICMP while serving HTTPS on port 443 normally. Similarly, `* * *` on a middle hop of `tracert` is harmless if the *later* hops still reply!

<!-- page -->

## Key Points

- **`ping`** tests reachability, latency (RTT), and packet loss using ICMP Echo.
- **`tracert` / `traceroute`** uses incrementing IP **TTL** values to map every router hop and find where traffic stops.
- **`nslookup` / `dig`** isolates DNS failures from IP routing failures (`ping 8.8.8.8` works + `ping domain` fails = DNS issue).
