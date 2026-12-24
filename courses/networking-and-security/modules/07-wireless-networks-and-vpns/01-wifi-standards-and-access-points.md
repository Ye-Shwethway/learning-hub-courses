# Wi-Fi Basics, Access Points, and Channels

**Wi-Fi** (the IEEE **802.11** family of standards) replaces Ethernet cables with radio waves. A **Wireless Access Point (AP)** bridges wireless clients onto your wired switch, broadcasting a network name called an **SSID** (Service Set Identifier).

Wi-Fi operates on three main radio **frequency bands**:
- **2.4 GHz:** travels farther through thick concrete hospital walls, but is slower and crowded (only **3 non-overlapping channels**: `1`, `6`, and `11`!).
- **5 GHz:** much faster and less crowded (many non-overlapping channels), but shorter range through walls.
- **6 GHz (Wi-Fi 6E / Wi-Fi 7):** fastest and cleanest, shortest range.

Modern Wi-Fi generations are numbered simply: **Wi-Fi 5** (802.11ac), **Wi-Fi 6 / 6E** (802.11ax), and **Wi-Fi 7** (802.11be).

## Worked Example: Checking Non-Overlapping 2.4 GHz Channel Assignments

```python
NON_OVERLAPPING_24 = {1, 6, 11}

def audit_ap_channels(aps: list[dict]) -> list[str]:
    warnings = []
    for ap in aps:
        if ap["band"] == "2.4GHz" and ap["channel"] not in NON_OVERLAPPING_24:
            warnings.append(f"{ap['name']}: channel {ap['channel']} overlaps neighbors")
    return warnings

aps = [
    {"name": "ward-a", "band": "2.4GHz", "channel": 1},
    {"name": "ward-b", "band": "2.4GHz", "channel": 3},
    {"name": "lobby", "band": "5GHz", "channel": 36},
]
print(audit_ap_channels(aps))
```

**Exact output:**
```text
['ward-b: channel 3 overlaps neighbors']
```

**Trace:**
1. `ward-a` uses 2.4 GHz channel `1` (clean).
2. `ward-b` uses 2.4 GHz channel `3`, which overlaps *both* channel 1 and channel 6, causing interference -> flagged!
3. `lobby` is on `5GHz`, where channel `36` does not overlap -> clean.

<!-- page -->

## Range vs Speed Trade-Off

> **Watch out:** Placing two adjacent 2.4 GHz access points on channels `1` and `2` (or `3`) causes **adjacent-channel interference**, which is actually *worse* for Wi-Fi performance than sharing the same channel cleanly! On 2.4 GHz, stick strictly to channels **1, 6, and 11**.

<!-- page -->

## Key Points

- A **Wireless Access Point (AP)** bridges Wi-Fi clients onto the wired LAN and advertises an **SSID**.
- **2.4 GHz** penetrates walls better (use only non-overlapping channels `1`, `6`, `11`); **5 GHz / 6 GHz** deliver higher speed with less congestion.
