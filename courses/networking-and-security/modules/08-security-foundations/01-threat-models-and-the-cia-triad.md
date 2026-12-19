# Threat Models and the CIA Triad

Security starts with **threat modeling**: asking *"What are we protecting, who might harm it, and what goes wrong if they do?"* Every security incident breaks at least one leg of the **CIA Triad**:
- **Confidentiality:** unauthorized people read private data (e.g. leaked patient records).
- **Integrity:** data is secretly altered or corrupted (e.g. a tampered lab result or dosage).
- **Availability:** legitimate users cannot reach the system when needed (e.g. ransomware locking hospital charts or a DDoS knocking the VPS offline).

Prioritize risks quantitatively with **`risk_score = likelihood * impact`** (each `1..5`) so you fix the highest-impact realistic threats first!

<!-- page -->

## Complete Worked Example: Prioritizing Hospital Risks

```python
threats = [
    {"name": "Ransomware on unpatched PC", "cia": "availability", "likelihood": 4, "impact": 5},
    {"name": "Plaintext HTTP login", "cia": "confidentiality", "likelihood": 3, "impact": 4},
    {"name": "Typo in public hours page", "cia": "integrity", "likelihood": 2, "impact": 1},
]

ranked = sorted(threats, key=lambda t: -(t["likelihood"] * t["impact"]))
for t in ranked:
    print(t["name"], t["likelihood"] * t["impact"])
# Ransomware on unpatched PC 20
# Plaintext HTTP login 12
# Typo in public hours page 2
```

<!-- page -->

## Infinite-Risk Paralysis Trap

**Watch out:**
- **Defending against imaginary movie-plot hackers while ignoring mundane failures:** A hospital is far more likely to lose patient access from an unbacked-up server disk or a phished staff password (`score = 20`) than from a satellite laser (`score = 1`). Threat modeling keeps your time focused on real, high-likelihood risks.

## Key Points
- The CIA triad covers **Confidentiality** (secrecy), **Integrity** (accuracy), and **Availability** (uptime).
- Rank threats by `likelihood * impact` so practical high-risk gaps get fixed first.
