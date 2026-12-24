# Image Pinning and the Latest Tag

## Explain

A Docker image reference like `nginx:1.27` contains a tag, and a tag is just a movable label. The publisher — or anyone who compromises the publisher's account — can point `nginx:1.27`, and especially `nginx:latest`, at completely different bytes tomorrow. Your next `docker compose pull` then runs code you never reviewed, with no change in your own files. Nothing in your repository records what actually ran yesterday, so you cannot reproduce it, audit it, or roll back to it precisely.

A digest is different. `nginx@sha256:<64 hex characters>` names the exact content by its hash. If the bytes change, the digest changes, and Docker refuses to silently substitute them. Pinning by digest turns an image reference into a verifiable fact. Tags still help humans read intent, so the common pattern is `nginx:1.27@sha256:...` — readable tag plus immutable digest.

Auto-update tools multiply the tag risk. Watchtower with `:latest` means an upstream compromise, a bad release, or a breaking change reaches your VPS at 3 a.m. with no human in the loop — and because Watchtower needs the Docker socket, the updater itself is host-root software. For the Creator's small fleet, the safer rhythm is deliberate updates: pin digests in compose, check for new releases on your schedule, read the changelog, update the digest in a commit, deploy, and watch the logs. Boring, reviewable, reversible.

Pinning is not paranoia about every image; it is about knowing which code you run. The same logic applies to base images in a Dockerfile: `FROM python:3.12-slim` floats, `FROM python:3.12-slim@sha256:...` is fixed until you choose otherwise.

<!-- page -->

## Example

```python
import re

def is_digest_pinned(ref):
    return bool(re.search(r"@sha256:[0-9a-f]{64}$", ref))

refs = [
    "nginx:latest",
    "nginx:1.27",
    "nginx:1.27@sha256:" + "a" * 64,
]
for r in refs:
    print(r[:28], is_digest_pinned(r))
```

## Trace

The regular expression asks for `@sha256:` followed by exactly 64 lowercase hex characters at the very end of the string. `nginx:latest` has no digest, so False. `nginx:1.27` is a specific tag but still a movable label, so False — this is the subtle case people over-trust. Only the third reference, carrying the full digest, returns True. The trace shows the three levels clearly: floating tag, named tag, immutable digest. Only the last one guarantees the bytes.

<!-- page -->

## Watch out

- `:latest` is not a version. It is whatever was pushed most recently, including mistakes and compromises.
- A version tag reduces surprise but does not remove it; tags can be re-pushed.
- Auto-update plus socket mount plus `:latest` stacks three risks into one unattended root-equivalent path.
- Pinning without ever updating is its own risk: schedule deliberate digest updates so security fixes still land.

## Key Points

- Tags are movable labels; digests are content hashes that cannot silently change.
- Pin production images by digest, keeping the tag for readability.
- Auto-updaters turn upstream incidents into your 3 a.m. incident; update deliberately instead.
- A pinned digest in version control is your audit trail and rollback point.
