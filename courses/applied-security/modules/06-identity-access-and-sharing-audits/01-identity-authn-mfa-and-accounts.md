# Identity, Authentication, MFA, and Account Lifecycle

## Identification vs. Authentication

Every access decision begins with two separate steps:
- **Identification:** claiming who you are (for example, typing your username or email).
- **Authentication:** proving that claim is true.

## The Three Authentication Factors and MFA

Authentication proofs fall into three categories, called **factors**:
1. **Something you know:** a password, passphrase, or PIN.
2. **Something you have:** a hardware security key (FIDO2/WebAuthn), an authenticator app (**TOTP** — Time-based One-Time Password), or a phone.
3. **Something you are:** a biometric such as a fingerprint or face scan.

**MFA** (**Multi-Factor Authentication**) requires proofs from **at least two different categories**. Two passwords is NOT MFA (both are "something you know"). A password plus a 6-digit authenticator app code IS MFA.

Not all MFA is equally strong: **SMS codes** can be intercepted via SIM swapping, while **phishing-resistant MFA** (hardware keys or passkeys bound to the real domain name) refuses to work on a look-alike phishing site.

<!-- page -->

## Worked Example: Auditing Account Lifecycle and MFA

Accounts that outlive their owner — such as a departed hospital staff member whose login was never disabled — are called **orphaned accounts**. Let's write a small audit check that flags accounts missing MFA, using weak SMS-only MFA for admins, or still active after departure.

```python
def audit_accounts(accounts: list[dict]) -> dict[str, list[str]]:
    findings = {"orphaned": [], "no_mfa": [], "weak_admin_mfa": []}
    for a in accounts:
        if a["active"] and a["departed"]:
            findings["orphaned"].append(a["user"])
        if a["active"] and a["mfa"] == "none":
            findings["no_mfa"].append(a["user"])
        if a["active"] and a["role"] == "admin" and a["mfa"] == "sms":
            findings["weak_admin_mfa"].append(a["user"])
    return findings

staff = [
    {"user": "alice", "role": "admin", "active": True, "departed": False, "mfa": "sms"},
    {"user": "bob", "role": "staff", "active": True, "departed": True, "mfa": "totp"},
    {"user": "cara", "role": "staff", "active": True, "departed": False, "mfa": "none"},
    {"user": "dan", "role": "admin", "active": True, "departed": False, "mfa": "fido2"},
]

print(audit_accounts(staff))
```

Output:
```text
{'orphaned': ['bob'], 'no_mfa': ['cara'], 'weak_admin_mfa': ['alice']}
```

**Trace:** `bob` has left (`departed: True`) yet his account is still `active: True` → flagged as `orphaned`. `cara` has no MFA → `no_mfa`. `alice` is an admin relying only on SMS → `weak_admin_mfa`. Only `dan` passes cleanly.

<!-- page -->

## Account Lifecycle Discipline

Every account has a lifecycle: **provisioning** (creating with minimum needed access), **review** (checking periodically that access is still needed), and **deprovisioning** (disabling immediately when someone leaves or changes role).

Watch out: **Shared accounts destroy accountability.** If five receptionists all log in as `frontdesk`, your audit logs cannot tell who exported a patient list — and when one person leaves, everyone's password has to change. Give every human their own named account.

## Key Points
- **MFA** requires two or more **different** factor categories (know, have, are).
- Prefer **TOTP** authenticator apps or **FIDO2/passkeys** over SMS, especially for admin accounts.
- Disable **orphaned accounts** on the day a staff member departs.
- Avoid shared human logins so logs preserve individual accountability.