## Explain

The first hour of an incident decides how bad the week becomes. The order is **contain, preserve, rotate, report**. Contain means stopping the damage from spreading: isolate the host, disable the compromised account or token, pause the bot, or block the offending address. Preserve means saving logs, timestamps, and screenshots before they rotate away or get cleaned up — without them you cannot know the scope. Rotate means changing every credential the attacker may have seen: passwords, API tokens, SSH keys, bot tokens, and sessions. Report means telling the people affected what happened, what you know, and what you do not know yet, without bluffing.

Monitoring is what makes the first hour start early. But silence is not success: a watch job that quietly stops running looks exactly like a quiet night. Every monitor must prove it ran — a heartbeat, a log line with what it checked and found, an alert when the check itself fails. Your trading watch, backup job, and tunnel watchdog all need this: a run that cannot check must report itself as not-run, never stay silent.

<!-- page -->

## Example

```python
def first_hour(contained, logs_saved, rotated, reported):
    if not contained:
        return "contain now"
    if not logs_saved:
        return "preserve logs"
    if not rotated:
        return "rotate credentials"
    if not reported:
        return "report"
    return "first hour complete"

print(first_hour(False, False, False, False))
print(first_hour(True, True, False, False))
print(first_hour(True, True, True, True))
```

<!-- page -->

## Trace

The first call is uncontained, so it returns `contain now` immediately, even though everything else is also missing — spreading damage outranks paperwork. The second call is contained with logs saved, so the checks fall through to rotation and return `rotate credentials`. The third passes every gate and reports completion. This priority chain is deliberate: each step protects the next, because rotating credentials while the attacker is still connected just hands them fresh ones to steal.

## Watch out

Do not clean up first and investigate later; wiping the host destroys the evidence that tells you whether patient data or tokens were taken. Do not announce 'all clear' from a silent monitor. And do not rotate only the one password you know leaked — rotate everything that account could reach.

<!-- page -->

## Key Points

- First-hour order: contain, preserve logs, rotate credentials, report.
- Preserve evidence before cleanup; scope comes from logs, not guesses.
- Rotate everything the compromised account could reach, not one password.
- Silence is not success: every monitor must prove it ran.