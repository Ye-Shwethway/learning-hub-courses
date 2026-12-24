# Resilience, RTO/RPO, and Physical Security

## Designing for Failure: Resilience

Availability is not just stopping attackers — hardware dies, power fails, and software updates break things. **Resilience** is the ability of a system to keep working or recover quickly when something goes wrong.

To plan recovery honestly, Security+ uses two simple time measurements:
- **RTO (Recovery Time Objective):** the maximum acceptable **downtime** — how quickly a service must be back online after an outage.
- **RPO (Recovery Point Objective):** the maximum acceptable **data loss** measured in time — how old the last backup can be. If you back up once every 24 hours, your RPO is 24 hours (you could lose up to a day's work).

## Single Points of Failure and Physical Controls

A **single point of failure (SPOF)** is any component whose failure takes down the whole system: one power supply, one internet link, or one unbacked-up disk. Adding **redundancy** (such as a **UPS** — Uninterruptible Power Supply — for clean shutdown during a power cut, or a second server) removes SPOFs.

Do not forget **physical security**: locked server rooms, visitor logs, CCTV, and **full-disk encryption** (like BitLocker or LUKS) so a stolen laptop or removed hard drive cannot be read.

<!-- page -->

## Worked Example: Checking Whether a Recovery Plan Meets RTO and RPO

Suppose a hospital reception system requires being back up within 60 minutes (`max_rto = 60`) and losing at most 15 minutes of new records (`max_rpo = 15`). Let's check two backup plans against those targets.

```python
def evaluate_plan(backup_interval_min: int, restore_time_min: int, max_rpo: int, max_rto: int) -> dict:
    meets_rpo = backup_interval_min <= max_rpo
    meets_rto = restore_time_min <= max_rto
    return {
        "meets_rpo": meets_rpo,
        "meets_rto": meets_rto,
        "compliant": meets_rpo and meets_rto,
    }

print("nightly_plan:", evaluate_plan(1440, 45, max_rpo=15, max_rto=60))
print("frequent_plan:", evaluate_plan(10, 35, max_rpo=15, max_rto=60))
```

Output:
```text
nightly_plan: {'meets_rpo': False, 'meets_rto': True, 'compliant': False}
frequent_plan: {'meets_rpo': True, 'meets_rto': True, 'compliant': True}
```

**Trace:** `nightly_plan` restores in 45 minutes (meeting `max_rto=60`), but only backs up every 1,440 minutes (24 hours), failing `max_rpo=15`. `frequent_plan` backs up every 10 minutes and restores in 35 minutes, passing both targets.

<!-- page -->

## Watch Out for RAID Misconceptions

Watch out: **RAID (mirroring data across two disks in the same server) is NOT a backup.** RAID protects availability if one physical disk dies, so the server keeps running. It does NOT protect against accidental deletion, database corruption, ransomware, or fire — because a delete or ransomware encryption is immediately mirrored onto both disks at once.

## Key Points
- **RTO** = max acceptable downtime; **RPO** = max acceptable data loss (backup frequency).
- Eliminate **single points of failure (SPOFs)** where downtime hurts most (UPS, redundant disks, off-site copies).
- **Physical security** (locked cabinets, full-disk encryption) protects hardware from theft and tampering.
- **RAID is for uptime, not backup** — you still need separate, versioned backups.