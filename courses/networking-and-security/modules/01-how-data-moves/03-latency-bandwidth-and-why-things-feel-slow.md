# Latency, Bandwidth, and Why Things Feel Slow

Two completely different numbers govern how fast a network feels:
- **Bandwidth (Mbps = megabits per second):** how *wide* the pipe is (how much data per second). Remember **`1 Byte = 8 bits`**, so a `100 Mbps` link moves at most `100 / 8 = 12.5 MB/s`!
- **Latency / RTT (Round-Trip Time, ms):** how long one tiny signal takes to go to the server and come back.

Upgrading from 50 Mbps to 1,000 Mbps speeds up a single giant 500 MB backup — yet does **nothing** for a chatty web app making 80 sequential round trips at `60 ms` RTT (`80 × 60 ms = 4.8 seconds` spent waiting!).

<!-- page -->

## Complete Worked Calculation: Bits vs Bytes & Chatty Round Trips

1. **Downloading a `10 MB` scan over a `20 Mbps` link with `40 ms` RTT:**
   - Bits to transfer: `10 MB × 8 bits/byte = 80 Mbits`.
   - Transfer time: `80 / 20 = 4.00 seconds` + `0.04 s` RTT = **`4.04 seconds`**.
2. **100 sequential `1 KB` API calls on a `1000 Mbps` link with `50 ms` RTT:**
   - Transfer time is ~`0.0008 s`, yet RTT waiting alone is `100 × 0.05 s =` **`5.00 seconds`**!

```python
def transfer_seconds(megabytes, mbps, rtt_ms=0.0, round_trips=1):
    bits_time = (megabytes * 8.0) / mbps
    rtt_time = (rtt_ms / 1000.0) * round_trips
    return bits_time + rtt_time

print(round(transfer_seconds(10, 20, 40, 1), 3))    # 4.04
print(round(transfer_seconds(0.1, 1000, 50, 100), 3))  # 5.001
```

<!-- page -->

## Units & Bottleneck Traps

**Watch out:**
- **Confusing `MB` (megabytes) with `Mb` (megabits):** ISPs advertise **Mbps** (lowercase `b` = bits), while file sizes are **MB** (uppercase `B` = bytes). Forgetting the `× 8` factor makes your transfer estimate 8× too optimistic!

## Key Points
- Bandwidth is pipe width (`Mbps`; divide by `8` for `MB/s`); latency (`RTT` in `ms`) is travel time.
- Large single transfers are bandwidth-bound; many sequential small requests are latency-bound.
