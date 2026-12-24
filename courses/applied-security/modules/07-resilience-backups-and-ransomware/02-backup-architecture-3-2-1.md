# Backup Architecture and the 3-2-1-1 Rule

## Backup Types: Full, Incremental, and Differential

Not every backup has to copy every gigabyte from scratch:
- **Full backup:** copies all selected data. Slowest to take and largest on disk, but fastest to restore (you only need that one archive).
- **Incremental backup:** copies only what changed **since the last backup of any kind**. Fast and small, but restoring requires the last full backup **plus every incremental** in order — if one middle file is corrupt, later incrementals cannot be restored.
- **Differential backup:** copies everything that changed **since the last full backup**. Grows larger each day, but restoring needs only the last full backup plus the **latest** differential.

## The 3-2-1-1 Backup Rule

To survive hardware failure, theft, fire, and ransomware, follow **3-2-1-1**:
- **3** copies of your data (the live copy + 2 backups).
- **2** different storage media or systems (for example, local disk + cloud object storage).
- **1** copy stored **off-site** (in a different building or cloud region).
- **1** copy **offline or immutable** (disconnected or write-once/append-only so ransomware running on your server cannot delete or encrypt it).

<!-- page -->

## Worked Example: Checking a Backup Strategy Against 3-2-1-1

Let's write a small checker that verifies whether a system's copies satisfy every part of 3-2-1-1.

```python
def check_3211(copies: list[dict]) -> dict[str, bool]:
    total_copies = len(copies) >= 3
    media_types = len({c["medium"] for c in copies}) >= 2
    has_offsite = any(c["offsite"] for c in copies)
    has_immutable_or_offline = any(c["immutable"] or c["offline"] for c in copies)
    return {
        "three_copies": total_copies,
        "two_media": media_types,
        "one_offsite": has_offsite,
        "one_immutable_or_offline": has_immutable_or_offline,
    }

copies = [
    {"medium": "vps_ssd", "offsite": False, "immutable": False, "offline": False},
    {"medium": "usb_drive", "offsite": False, "immutable": False, "offline": True},
    {"medium": "cloud_bucket", "offsite": True, "immutable": True, "offline": False},
]

print(check_3211(copies))
```

Output:
```text
{'three_copies': True, 'two_media': True, 'one_offsite': True, 'one_immutable_or_offline': True}
```

**Trace:** There are 3 copies across 3 distinct media (`vps_ssd`, `usb_drive`, `cloud_bucket`), at least one is `offsite` (`cloud_bucket`), and at least one is `offline` or `immutable` (both the unplugged USB drive and the version-locked cloud bucket qualify). Every check returns `True`.

<!-- page -->

## Encrypt Your Off-Site Backups

Because off-site backups live outside your direct physical control, encrypt them before upload (for example, with tools like `restic` or `borg`) — and store the backup encryption key separately from the backup itself (e.g., in your password manager and a printed emergency sheet).

Watch out: **A backup stored on the same VPS disk or mounted permanently with write permissions is destroyed by the same incident that destroys the server.** If an attacker gains root on your VPS and your backup bucket uses a read/write/delete key sitting on that VPS, they will wipe your backups before encrypting the server.

## Key Points
- **Full** = slowest to write, fastest to restore; **Incremental** = smallest, needs whole chain; **Differential** = full + latest differential.
- **3-2-1-1:** 3 copies, 2 media types, 1 off-site, 1 offline or immutable.
- Never let a production server hold a credential that can **delete** its own off-site backups.
- Encrypt off-site backups and keep the decryption key safe outside the server.