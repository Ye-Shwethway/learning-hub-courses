# What to Do When Something Goes Wrong: Incident Response

When a workstation gets infected or a server account is breached, panic causes mistakes (like powering off a machine without preserving logs, or leaving an infected laptop plugged into the LAN while it spreads!).

A **Cybersecurity Incident Response Plan (IRP)** follows six clear phases:
1. **Preparation:** have backups, contact numbers, and basic logging ready *before* trouble hits.
2. **Identification / Triage:** confirm whether an alert is real and assess severity.
3. **Containment:** stop the bleeding immediately — unplug the infected PC's Ethernet cable / turn off Wi-Fi, revoke the compromised password/token.
4. **Eradication:** remove the malware, patch the vulnerability, wipe and rebuild compromised hosts cleanly.
5. **Recovery:** restore clean data from verified backups and monitor closely.
6. **Lessons Learned:** document what happened and tighten controls so it cannot repeat.

## Worked Example: Ordering Incident Response Phases

```python
IR_PHASES = [
    "Preparation",
    "Identification",
    "Containment",
    "Eradication",
    "Recovery",
    "Lessons Learned",
]

def next_ir_phase(current: str) -> str:
    idx = IR_PHASES.index(current)
    return IR_PHASES[idx + 1] if idx + 1 < len(IR_PHASES) else "Complete"

print("After Containment ->", next_ir_phase("Containment"))
print("After Recovery    ->", next_ir_phase("Recovery"))
```

**Exact output:**
```text
After Containment -> Eradication
After Recovery    -> Lessons Learned
```

**Trace:**
1. Containment comes *before* Eradication: isolate the infected device first so it cannot spread across the LAN while you investigate!
2. Recovery is always followed by Lessons Learned so the same gap is permanently closed.

<!-- page -->

## Contain Before You Wipe

> **Watch out:** Do **not** restore a clean backup onto a still-infected network before completing **Containment** and **Eradication**! If the attacker's backdoor or infected neighbor PC is still active, it will immediately re-encrypt the freshly restored server.

<!-- page -->

## Key Points

- The 6 IR phases: **Preparation -> Identification -> Containment -> Eradication -> Recovery -> Lessons Learned**.
- **Containment** (isolating the host, revoking stolen keys) stops the spread immediately.
- Never skip **Lessons Learned** — every incident should leave your network stronger than before.
