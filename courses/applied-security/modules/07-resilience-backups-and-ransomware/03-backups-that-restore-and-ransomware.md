# Case Study: Backups That Actually Restore & Ransomware Playbook

> **Case-Study Addition** (tied to Security+ Ch 9 — Resilience & Recovery): turns backup theory into a concrete restore-drill check and a calm ransomware response sequence for a small hospital or personal VPS.

## An Untested Backup Is a Wish

Many teams discover on the worst day of the year that their nightly backup script has been silently saving empty 0-byte files for six months, or that nobody knows the decryption passphrase.

A backup counts as real only after a **restore drill**:
1. Copy the backup archive into a **clean, isolated test folder** (never overwrite live data during a drill).
2. Decrypt and extract it using the documented recovery key.
3. Verify file checksums (SHA-256) and confirm the database or application actually opens and reads real rows.

## Ransomware First-Hour Playbook

If a workstation or server shows ransom notes or mass-encrypted files:
1. **Isolate immediately:** unplug the Ethernet cable and turn off Wi-Fi (or block network access in the VPS control panel). Do **not** shut down blindly if you need volatile evidence, but stopping network spread comes first.
2. **Protect backups:** confirm your offline/immutable backups are disconnected and untouched.
3. **Do not pay in panic:** paying funds criminals and does not guarantee a working decryptor or that data was not copied.
4. **Rebuild clean, then restore:** wipe and reinstall the affected machine from trusted media, patch the entry hole, rotate exposed credentials, and restore from the last **known-good** backup before the infection date.

<!-- page -->

## Worked Example: Automated Restore Verification

Let's simulate a restore-drill verifier that checks the archive is non-empty, matches its recorded SHA-256 hash, and was tested recently (within 30 days).

```python
import hashlib

def verify_restore_drill(restored_bytes: bytes, expected_sha256: str, days_since_drill: int) -> list[str]:
    issues = []
    if len(restored_bytes) == 0:
        issues.append("empty_backup")
    actual = hashlib.sha256(restored_bytes).hexdigest()
    if actual != expected_sha256:
        issues.append("checksum_mismatch")
    if days_since_drill > 30:
        issues.append("drill_overdue")
    return issues

payload = b"patient_id,name\n1,Sample\n"
good_hash = hashlib.sha256(payload).hexdigest()

print("healthy:", verify_restore_drill(payload, good_hash, 10))
print("stale_empty:", verify_restore_drill(b"", good_hash, 45))
```

Output:
```text
healthy: []
stale_empty: ['empty_backup', 'checksum_mismatch', 'drill_overdue']
```

**Trace:** When `payload` is non-empty, matches `good_hash`, and was drill-tested 10 days ago, `issues` is empty `[]`. An empty archive that has not been tested in 45 days triggers all three alerts immediately instead of hiding silently.

<!-- page -->

## Choosing the Right Restore Point

Watch out: **Restoring yesterday's backup onto an infected machine — or restoring a backup taken AFTER the attacker broke in — puts the attacker right back inside.** Always rebuild the OS clean first, check when the intrusion started, and restore from a clean snapshot taken *before* the compromise.

## Key Points
- Schedule regular **restore drills** into an isolated test location; verify both checksums and readable data.
- On ransomware: **isolate network first**, protect offline/immutable backups, rebuild clean, rotate credentials, then restore.
- Never restore onto a dirty machine without wiping and fixing the initial entry point.
- Keep your recovery key and restore instructions printed or stored outside the systems being backed up.