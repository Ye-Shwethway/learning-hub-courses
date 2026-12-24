## Explain

Sharing answers two separate questions: **who can reach this file**, and **what can they do once inside**? Named sharing grants access to specific people or groups, so access can be reviewed, expired, and revoked person by person. Anyone-with-the-link sharing grants access to whoever possesses the URL. The link becomes a bearer credential: it can be forwarded, pasted into chats, indexed by mistake, or kept by someone who has left the organisation, and you usually cannot tell which person used it.

Role matters just as much. A viewer can read and often copy or download. A commenter can discuss. An editor can change content, and depending on settings may reshare it. An owner controls ownership, deletion, and sharing policy itself. The dangerous combination is therefore not simply “shared”; it is **broad reach plus powerful role**, especially anyone-with-the-link plus editor. A public read-only poster may be intentional. A payroll sheet editable by anyone with the link is an incident waiting for a forwarded message.

A Drive audit lists files, owners, access, roles, and last modification, sorted by sensitivity, breadth, and role. For each item ask who needs it, for how long, and at what minimum role. Replace link access with named people, downgrade unnecessary editors, transfer ownership from departed accounts, and record exceptions deliberately.

<!-- page -->

## Example

Suppose an audit returns three files: a public timetable, a staff roster shared by link as viewer, and a budget shared by link as editor. Only the budget is immediately critical, because an unknown link holder can alter figures. The roster is still sensitive because names and phone numbers can be copied. The timetable may be acceptable if publication was intended. Context decides; the audit supplies facts, not automatic verdicts.

```python
files = [
    {"name": "timetable", "access": "anyone_with_link", "role": "viewer"},
    {"name": "roster", "access": "anyone_with_link", "role": "viewer"},
    {"name": "budget", "access": "anyone_with_link", "role": "editor"},
]

def risky(files):
    return [f["name"] for f in files
            if f["access"] == "anyone_with_link" and f["role"] in {"editor", "owner"}]

print(risky(files))  # ['budget']
```

<!-- page -->

## Trace

The function examines the timetable first: access is broad, but the role is only viewer, so both conditions do not hold and it is skipped. The roster is skipped for the same mechanical reason, even though a human reviewer may still restrict it because its contents are sensitive. The budget passes both tests — anyone-with-the-link and editor — so its name is collected. The output is `['budget']`. Notice what the code cannot know: whether publication was intended, what the file contains, or whether a named editor is trustworthy. Automation narrows the queue; judgement closes it.

Repeat the audit after remediation: success is no unexplained broad-and-powerful sharing, clear owners, and exceptions with an approver and review date.

## Watch out

- Removing a person does not recall copies they already downloaded.
- “Restricted” on a folder does not guarantee every file inside has the same setting; check inherited and direct permissions.
- View-only is not confidentiality if viewers can download, print, or screenshot.

## Key Points

- Named access is accountable; link access is a transferable bearer credential.
- Risk rises when broad reach combines with editor or owner power.
- Audit by sensitivity, breadth, and role, then apply least privilege and re-check.