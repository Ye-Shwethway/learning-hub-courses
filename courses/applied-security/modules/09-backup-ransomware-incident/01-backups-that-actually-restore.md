## Explain

A backup is not a copy you hope exists. It is a copy you have restored, on a different surface, and checked. The classic rule is **3-2-1**: three copies of the data, on two different media types, with one copy offsite. For your systems that might mean the live Orison core on the workspace, a versioned copy in Drive, and an offline SSD that is unplugged when not updating. The offline copy matters because ransomware, a mistaken delete, or a compromised account can reach everything that stays connected and writable.

Versioning is the second half. A mirror that instantly copies a deletion or an encrypted file faithfully destroys your recovery point. Keep dated versions, so you can go back to before the bad event, not only to last night. For hospital sheets, that means the live workbook plus dated snapshots, never a single synced copy overwriting itself. For the bot and VPS, it means config and state backed up separately from code, because code can be rebuilt from GitHub but state, logs, and allowlists cannot.

Finally, test the restore. A backup job that reports success every night can still be restoring empty folders, a database that will not open, or files owned by the wrong account. Schedule a restore drill: pick one real file, restore it to a scratch location, open it, and record the date.

<!-- page -->

## Example

```python
def backup_health(copies, media, offsite, offline, days_since_test):
    problems = []
    if copies < 3: problems.append("need 3 copies")
    if media < 2: problems.append("need 2 media types")
    if offsite < 1: problems.append("need 1 offsite copy")
    if offline < 1: problems.append("need 1 offline copy")
    if days_since_test is None or days_since_test > 30:
        problems.append("restore test overdue")
    return problems

print(backup_health(3, 2, 1, 1, 12))
print(backup_health(2, 1, 0, 0, None))
```

<!-- page -->

## Trace

The first call passes every gate: three copies, two media, one offsite, one offline, and a restore test twelve days ago, so the list stays empty and prints `[]`. The second call fails each check in order. Copies and media are short, nothing is offsite or offline, and `days_since_test` is `None`, meaning never tested, which the code treats as overdue rather than unknown-but-fine. It prints all five problems. Notice the function checks structure, not hope: a green backup log alone would not satisfy the last line.

## Watch out

Do not count two folders on the same disk as two media, or a cloud folder synced from the same compromised account as offline. Do not test-restore over the live file. Restore beside it, compare, then delete the scratch copy.

<!-- page -->

## Key Points

- 3-2-1: three copies, two media types, one offsite — plus one offline copy ransomware cannot reach.
- Versioned, dated snapshots beat a live mirror that copies deletions instantly.
- An untested backup is a guess; drill the restore and record the date.
- Back up state and config, not only code you can rebuild.