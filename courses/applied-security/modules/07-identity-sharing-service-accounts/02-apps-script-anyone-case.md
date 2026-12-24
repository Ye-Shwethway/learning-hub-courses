## Explain

A real case makes a common confusion visible. An Excel macro synchronisation tool used a Google Apps Script web app as its bridge. During review, the deployment was found accessible to **Anyone**, so it was archived. That action was correct, but it raises the key question: exactly which door did archiving close?

There are three different doors. **Sharing** controls who can open the underlying file, such as the spreadsheet or script project. **Publish to web** creates a public, read-oriented published version of a document or sheet, often with its own URL. An **Apps Script deployment** publishes executable code as a web app or API; its settings include who may access it and whose identity the code runs as. These doors have separate URLs, separate settings, and separate revocation actions. Closing one does not automatically close the others.

The deployment door deserves special respect because it is not merely viewing data. A web app can run logic, read or write connected resources, and act with the deployer's authority if configured to execute as the owner. “Anyone” access therefore means an unauthenticated stranger who finds the URL may be able to trigger that logic, subject to what the code itself checks. Obscurity of the URL is not authentication.

<!-- page -->

## Example

Imagine the sync bridge after remediation. The spreadsheet is shared only with named staff. Publish-to-web is off. The old Anyone deployment is archived, and any replacement deployment requires sign-in from the organisation. Only then have all three doors been inspected. If staff merely unshared the spreadsheet but left the Anyone deployment live, the executable endpoint could remain reachable. If they archived the deployment but left publish-to-web on, a public copy could remain readable.

```python
state = {"sharing_anyone": False, "publish_to_web": True, "deployment_anyone": False}

def open_doors(state):
    doors = []
    if state["sharing_anyone"]:
        doors.append("sharing")
    if state["publish_to_web"]:
        doors.append("publish")
    if state["deployment_anyone"]:
        doors.append("deployment")
    return doors

print(open_doors(state))  # ['publish']
```

<!-- page -->

## Trace

The function checks sharing first and finds it closed, so nothing is added. It then checks publish-to-web and finds it open, so `"publish"` is appended. Finally it checks the deployment, which has been archived and is no longer Anyone-accessible, so nothing more is added. The result, `['publish']`, tells the reviewer the job is not finished. Each door needs its own evidence: sharing list, published state, and active deployments with access and execute-as settings.

When you find an Anyone deployment, preserve the facts before changing them: deployment identifier, version, access setting, execute-as identity, and what resources the code can touch. Then archive or restrict it, rotate any secrets the code used, review logs for unexpected calls, and test the old URL from a signed-out context. A replacement should authenticate callers, validate input, use least-privilege scopes, and fail closed.

## Watch out

- Archiving a deployment does not unshare files or unpublish a document.
- “Execute as me” plus Anyone access can turn your authority into a public service.
- Deleting a shortcut or removing a menu link does not revoke a live URL.

## Key Points

- Sharing, publish-to-web, and deployment are three separate doors.
- A deployment runs code, so Anyone access is an executable exposure.
- Remediate and verify every door, then check logs and rotate exposed secrets.