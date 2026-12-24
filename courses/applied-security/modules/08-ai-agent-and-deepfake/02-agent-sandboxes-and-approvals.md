## Explain

An AI agent with tools can act faster and more broadly than a person clicking through screens. That power needs containment before an incident, not apologies afterwards. Rogue-agent incidents usually follow a pattern: excessive permissions, ambiguous instructions, untrusted input, weak approval, and no effective stop mechanism combine until the agent deletes, sends, buys, publishes, or exposes something beyond its mandate. The agent need not be malicious; a confident mistake at machine speed is enough.

A sandbox limits where the agent can operate. Give it a dedicated workspace, restricted network access, scoped credentials, resource quotas, and no access to unrelated files or production systems. Separate read-only exploration from write access. Use snapshots or versioning so changes can be rolled back. The sandbox should assume the model may be manipulated or simply wrong, and make the blast radius small anyway.

Approval gates protect consequential actions. Sending external messages, deleting data, changing permissions, spending money, deploying code, and contacting people should require a clear preview and explicit human approval unless a narrow, pre-approved rule applies. Approval must show the exact action, destination, amount, and irreversible effects; a vague “continue?” button trains people to click through.

<!-- page -->

## Example

A file-organising agent may read a folder and propose moves freely. Moving files inside its sandbox can be automatic if reversible. Permanently deleting files, emailing staff, or changing sharing permissions should stop for approval. This preserves speed for low-risk work while placing human judgement at the point of consequence.

```python
def needs_approval(action, amount=0):
    if action in {"delete", "send_external", "change_permissions", "deploy"}:
        return True
    return action == "pay" and amount > 50

print(needs_approval("move_in_sandbox"))  # False
print(needs_approval("delete"))           # True
print(needs_approval("pay", 75))          # True
```

Budgets and rate limits add another layer. Cap spending, messages, downloads, and runtime. Provide a kill switch that actually revokes tool access, not merely closes a chat window. Log instructions, tool calls, approvals, and outputs so an incident can be reconstructed.

<!-- page -->

## Trace

The first call names a reversible sandbox move. It is not in the high-risk set and is not a payment, so the function returns `False`. The second call names deletion, which is in the set, so approval is required immediately. The third call is a payment of 75, above the threshold of 50, so approval is also required. A payment of 50 or less would pass this simple rule, which shows why thresholds must match real risk and why cumulative spending also needs a cap.

After an incident, stop the agent, revoke credentials, preserve logs, identify affected resources, roll back where possible, and only then redesign permissions. Do not simply rerun with a sterner prompt; change the containment so the same failure cannot cause the same harm.

## Watch out

- Approval fatigue is a vulnerability; reserve gates for genuinely consequential actions and make previews specific.
- A sandbox with production credentials is not meaningfully sandboxed.
- “The agent promised not to” is not a control.

## Key Points

- Contain agents with dedicated workspaces, scoped credentials, quotas, and rollback.
- Gate irreversible, external, financial, and permission-changing actions.
- Keep a real kill switch and complete audit logs.