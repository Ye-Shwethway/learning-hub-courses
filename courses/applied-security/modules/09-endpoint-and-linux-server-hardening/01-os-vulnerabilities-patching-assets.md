# OS Hardening, Patching, and Asset Inventory

## You Cannot Protect What You Don't Know You Own

Endpoint security starts with an **asset inventory**: a plain list of every laptop, desktop, phone, and VPS you run, its OS version, who owns it, and what services run on it. Forgotten machines miss updates and become easy entry points.

## Hardening Baselines and Patching

**Hardening** means reducing a machine's **attack surface** to only what it needs:
1. **Remove unused software and services:** every extra daemon or browser extension is extra code an attacker can exploit.
2. **Apply security patches promptly:** vendors publish fixes for known **CVEs** (Common Vulnerabilities and Exposures). Turn on automatic security updates for OS packages and browsers.
3. **Host-based defenses:** keep **full-disk encryption** enabled on laptops, run built-in **anti-malware / EDR** (Endpoint Detection and Response, such as Windows Defender), and keep the host firewall turned on.
4. **End-of-life (EOL) software:** when a vendor stops releasing security patches for an OS version (for example, Ubuntu 18.04 or Windows 10 past support), no firewall trick makes it safe — plan the upgrade before EOL arrives.

<!-- page -->

## Worked Example: Prioritizing Patch Triage on Your Fleet

Given a small asset inventory with pending security updates, let's sort which machines need patching first: EOL machines and internet-facing servers with critical CVEs go to the top.

```python
def triage_hosts(hosts: list[dict]) -> list[str]:
    def priority(h: dict) -> tuple:
        return (
            0 if h["eol"] else 1,
            0 if h["internet_facing"] else 1,
            -h["max_cvss"],
            h["name"],
        )
    return [h["name"] for h in sorted(hosts, key=priority)]

fleet = [
    {"name": "office-pc-1", "eol": False, "internet_facing": False, "max_cvss": 7.5},
    {"name": "vps-forms", "eol": False, "internet_facing": True, "max_cvss": 9.8},
    {"name": "old-lab-box", "eol": True, "internet_facing": False, "max_cvss": 6.0},
    {"name": "vps-bot", "eol": False, "internet_facing": True, "max_cvss": 8.1},
]

print("patch_order:", triage_hosts(fleet))
```

Output:
```text
patch_order: ['old-lab-box', 'vps-forms', 'vps-bot', 'office-pc-1']
```

**Trace:** `priority` builds a tuple where smaller values sort first. `old-lab-box` is `eol=True`, so it gets `0` in position 1 (urgent replacement/isolation). Next come internet-facing servers sorted by highest **CVSS** severity score (`vps-forms` at 9.8 before `vps-bot` at 8.1), and finally internal `office-pc-1`.

<!-- page -->

## Watch Out for "Never Reboot" Servers

Watch out: **Installing a Linux kernel security patch without rebooting leaves the old vulnerable kernel running in memory.** Check `/var/run/reboot-required` on Ubuntu/Debian servers and schedule brief maintenance reboots so kernel fixes actually take effect.

## Key Points
- Maintain a live **asset inventory** of all endpoints and servers.
- **Hardening** = remove unused services, enable automatic security updates, enable disk encryption and host firewall.
- Replace **End-of-Life (EOL)** operating systems before vendor patches stop.
- Kernel patches require a reboot (or livepatch) to take effect.