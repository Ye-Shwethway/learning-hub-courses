## Explain

Voice-clone fraud uses synthetic speech to imitate a trusted person, often a manager, doctor, relative, or finance officer. A short sample from a video, meeting, or social post may be enough to produce a convincing voice. The caller then creates urgency and secrecy: transfer money now, share a code, open a door, send records, or do not tell anyone. This is vishing — voice phishing — upgraded by deepfake audio.

The defence is procedural, not perceptual. Staff should not be asked to decide whether a voice “sounds real”, because clones improve and stress makes judgement worse. Instead, any sensitive request triggers the **callback rule**: hang up, call the person back on a known number from the directory, and confirm through a second channel such as a trusted messaging account or in-person check. A code word agreed in advance can add protection for high-risk requests, provided it is not written in shared documents or reused carelessly.

This protects staff as much as money. A clear rule gives a junior employee permission to pause a senior-sounding caller without feeling insubordinate. Leaders must state in advance that verification is expected, delay is acceptable, and no genuine urgent request will punish staff for checking. Without that cultural backing, attackers exploit hierarchy as effectively as technology.

<!-- page -->

## Example

A caller sounding like the director asks a cashier to send an urgent payment and keep it confidential. The cashier does not debate the voice. She ends the call, dials the director's known number, and sends a message through the established staff channel. The real director knows nothing about the payment. The fraud fails because the request could not survive independent verification.

```python
def may_proceed(sensitive, callback_done, second_channel_done):
    if not sensitive:
        return True
    return callback_done and second_channel_done

print(may_proceed(True, False, True))   # False
print(may_proceed(True, True, True))    # True
print(may_proceed(False, False, False)) # True
```

<!-- page -->

## Trace

For the sensitive payment, callback has not been done, so even with a second-channel message the `and` condition fails and the result is `False`. When both callback and second channel are complete, the result becomes `True`, although normal payment approval and limits still apply. A non-sensitive request, such as asking for office hours, does not need this heavy process. Proportionality keeps the rule usable.

Prepare before an incident: publish known callback numbers, agree code words for exceptional requests, train staff with realistic drills, and define who can authorise payments or record release. During a suspicious call, note the number, time, exact request, and any account details, then report through the normal incident route. Never call back a number supplied by the caller; that may simply reconnect you to the attacker.

## Watch out

- Caller ID can be spoofed, and a familiar voice is not authentication.
- Urgency, secrecy, and bypassing normal process are red flags, not reasons to hurry.
- Code words fail if they are shared widely, written beside phones, or never changed after exposure.

## Key Points

- Do not judge deepfakes by ear; verify by procedure.
- Sensitive requests require callback to a known number plus a second channel.
- Leaders must protect staff who pause and verify.