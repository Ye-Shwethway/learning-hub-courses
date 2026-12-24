# Monitoring, Logs, and the Incident Response Lifecycle

## Why Logs Matter

When something goes wrong at 2 a.m., memory is unreliable — **logs** are the facts. On a Linux VPS, key log sources include:
- Authentication logs (`/var/log/auth.log` or `journalctl -u ssh`): logins, failed SSH attempts, `sudo` usage.
- Web/proxy access logs (`/var/log/nginx/access.log`): who hit which URL, HTTP status codes, spikes in `401`/`403`/`500`.
- Application logs (`journalctl -u forms-web`): form errors, rate-limit trips, unexpected restarts.

In larger environments, a **SIEM** (Security Information and Event Management) collects logs from all servers into one central place so an attacker cannot erase the only copy on a compromised machine. Even on two VPS servers, keeping accurate **NTP** (Network Time Protocol) clock sync and backing up or forwarding critical logs makes timelines readable.

## The Six Phases of Incident Response (NIST / Security+)

1. **Preparation:** backups, contact list, playbooks, and logs ready *before* anything happens.
2. **Detection & Analysis:** spotting an anomaly and confirming whether it is a real incident or a false positive.
3. **Containment:** stopping the bleeding (isolate host, revoke leaked token, block IP).
4. **Eradication:** removing the root cause (wipe compromised box, patch vulnerability, remove rogue SSH keys).
5. **Recovery:** restoring clean data and monitoring closely as service returns.
6. **Lessons Learned (Post-Incident Activity):** updating checklists and controls so the same mistake cannot repeat.

<!-- page -->

## Worked Example: Detecting Suspicious Log Spikes

Let's parse a small list of structured log events to flag any IP with a burst of `401` (Unauthorized) responses or an unexpected `sudo` event by a non-admin user.

```python
ADMINS = {"adminuser"}

def detect_alerts(events: list[dict]) -> list[str]:
    alerts = []
    auth_fails: dict[str, int] = {}
    for e in events:
        if e["kind"] == "http" and e["status"] == 401:
            auth_fails[e["ip"]] = auth_fails.get(e["ip"], 0) + 1
        elif e["kind"] == "sudo" and e["user"] not in ADMINS:
            alerts.append(f"unexpected_sudo:{e['user']}")
    for ip, count in auth_fails.items():
        if count >= 3:
            alerts.append(f"http_401_burst:{ip}")
    return sorted(alerts)

sample_events = [
    {"kind": "http", "ip": "198.51.100.7", "status": 401},
    {"kind": "http", "ip": "198.51.100.7", "status": 401},
    {"kind": "http", "ip": "198.51.100.7", "status": 401},
    {"kind": "sudo", "user": "formsapp"},
    {"kind": "sudo", "user": "adminuser"},
]

print(detect_alerts(sample_events))
```

Output:
```text
['http_401_burst:198.51.100.7', 'unexpected_sudo:formsapp']
```

**Trace:** `198.51.100.7` triggered three `401` errors → flagged as `http_401_burst`. `formsapp` (a non-admin service account) attempted `sudo` → flagged immediately as `unexpected_sudo`, while normal `adminuser` sudo passes quietly.

<!-- page -->

## Watch Out for Unsynchronized Clocks

Watch out: **If two servers have different system clocks, reconstructing an attack timeline becomes nearly impossible.** Keep `systemd-timesyncd` (NTP) active and log timestamps in **UTC** so logs from your VPS, Cloudflare, and laptop line up to the second.

## Key Points
- Logs (`auth.log`, web access logs, app journals) are your primary evidence; keep clocks synced in **UTC** via NTP.
- Know the six IR phases in order: **Preparation → Detection & Analysis → Containment → Eradication → Recovery → Lessons Learned**.
- Never skip **Lessons Learned** — every incident should produce at least one concrete checklist or config improvement.