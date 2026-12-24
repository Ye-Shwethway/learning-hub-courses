## Explain

Hospitals are a favourite ransomware target: care cannot wait, records are sensitive, and downtime pressure pushes victims to pay quickly. A small hospital PC, a shared folder, or the VPS running your bot are all plausible entry points — a phished staff member, an exposed service, or a reused password is enough. The playbook must therefore be decided before the incident, when you are calm, not invented beside an encrypted screen.

Step one is **isolate**: disconnect the affected host from the network so encryption cannot spread to shared folders, synced Drive, or other machines. Do not wipe or reboot repeatedly; preserve the machine as evidence. Step two is **assess**: what is encrypted, when did it start, what else did that account touch, and do clean backups exist from before the infection? Step three is the **pay decision**. Paying funds criminals, guarantees nothing, may break sanctions rules, and marks you as a payer. With tested offline backups, the answer is normally rebuild, not pay. Step four is **rebuild clean**: fresh install, patched, credentials rotated, then restore data from a pre-infection version — never restore executables or configs blindly from the infected period.

<!-- page -->

## Example

```python
def response_plan(encrypted_files, ransom_note, offline_backup):
    if encrypted_files == 0 and not ransom_note:
        return ["monitor"]
    steps = ["isolate host", "preserve evidence", "notify Creator"]
    if offline_backup:
        steps.append("rebuild from offline backup")
    else:
        steps.append("assess recovery options")
    if ransom_note:
        steps.append("do not pay yet")
    return steps

print(response_plan(400, True, True))
print(response_plan(0, False, True))
```

<!-- page -->

## Trace

The first call sees 400 encrypted files and a ransom note, so it skips the monitor branch and builds the incident steps in order: isolate, preserve, notify. Because an offline backup exists, it chooses rebuild over assessing other recovery options, then appends the pay warning last, because that decision comes after containment, not before. The second call has no encryption and no note, so it returns only `["monitor"]`. The order is the lesson: containment first, evidence second, money last.

## Watch out

Never reconnect the infected host 'just to copy files off' — that is how one PC becomes the whole ward. Never restore the newest backup without checking its date against the infection start; it may already contain encrypted or planted files. And never let staff negotiate with attackers from hospital accounts.

<!-- page -->

## Key Points

- Hospitals are targeted because downtime pressure makes payment tempting; decide the playbook in advance.
- Isolate first, preserve evidence, assess scope, then decide.
- Tested offline backups make 'do not pay, rebuild' a real option.
- Rebuild clean, rotate credentials, restore pre-infection data only.