# Backups, Storage Basics, and Disaster Recovery

Hardware fails, staff accidentally delete folders, and ransomware encrypts live disks. Two concepts protect your data — and beginners often confuse them:
- **RAID (disk mirroring/striping):** keeps a server running if one physical hard drive dies (**availability**), but if you delete a file or ransomware encrypts it, RAID copies the deletion/encryption to the second drive instantly! **RAID is NOT a backup.**
- **Backups:** point-in-time copies you can restore after deletion, fire, or ransomware.

Follow the classic **3-2-1 backup rule**:
- **3** total copies of your data (1 live + 2 backups).
- **2** different media types (e.g., local NAS + cloud storage).
- **1** copy stored **offsite** (and ideally **offline or immutable** so ransomware on your LAN cannot wipe it!).

Three backup types: **Full** (everything), **Incremental** (only changes since the *last* backup — fastest, smallest), and **Differential** (all changes since the last *full* backup).

## Worked Example: Auditing a Backup Plan Against the 3-2-1 Rule

```python
def check_321(copies: int, media_types: int, has_offsite: bool, tested_restore: bool) -> list[str]:
    gaps = []
    if copies < 3:
        gaps.append("need at least 3 total copies")
    if media_types < 2:
        gaps.append("need at least 2 distinct media types")
    if not has_offsite:
        gaps.append("missing offsite copy")
    if not tested_restore:
        gaps.append("restore has never been tested")
    return gaps

print("weak plan:", check_321(2, 1, False, False))
print("good plan:", check_321(3, 2, True, True))
```

**Exact output:**
```text
weak plan: ['need at least 3 total copies', 'need at least 2 distinct media types', 'missing offsite copy', 'restore has never been tested']
good plan: []
```

**Trace:**
1. The weak plan fails every clause of 3-2-1 plus has never tested restoring a file.
2. The good plan has 3 copies across 2 media types, 1 offsite, and a verified restore drill -> `[]` (no gaps).

<!-- page -->

## An Untested Backup Is Just a Hope

> **Watch out:** **RAID is not a backup, and an untested backup is not a backup!** Many organizations discover their nightly backup script has been silently saving empty 0-byte archives for six months — on the exact morning a disk dies. Schedule a periodic **restore drill** onto a separate test folder to prove your backups actually work.

<!-- page -->

## Key Points

- **RAID** protects against a single drive failure, never against accidental deletion or ransomware.
- Follow **3-2-1**: 3 copies, 2 media types, 1 offsite (and offline/immutable against ransomware).
- Always run periodic **restore tests** to prove backups are readable and complete.
