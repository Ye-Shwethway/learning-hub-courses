# Case Study: Containers, Docker Socket Risk, and Image Pinning

> **Case-Study Addition** (tied to Security+ Ch 10 — Virtualization & Containers): hardens Docker workloads on your VPS servers by explaining container isolation limits, the `/var/run/docker.sock` root-equivalent trap, and image pinning.

## Containers vs. Virtual Machines

A **container** (such as Docker) packages an application and its libraries, but **shares the host Linux kernel** with every other container on that VPS. That makes containers fast and lightweight, but their isolation boundary is thinner than a full VM.

## Three Real-World Docker Traps on a VPS

1. **Mounting `/var/run/docker.sock` inside a container (or adding an untrusted user to the `docker` group):** the Docker daemon runs as **root**. Anyone who can talk to `docker.sock` can start a new container that mounts the host's `/` filesystem and reads or edits `/etc/shadow` — giving instant **full root access** on the VPS.
2. **Running processes as `root` inside the container (`--privileged` or no `USER` directive):** if an attacker breaks out of the app or mounts a host volume, running as container UID 0 makes privilege escalation far easier. Always set a non-root `USER` and never use `--privileged` unless strictly required.
3. **Pulling `:latest` instead of pinning a version or SHA-256 digest:** `:latest` is a moving target. Tomorrow's rebuild might pull a silently altered or compromised image. Pin explicit versions — or better, immutable digests (`image@sha256:...`).

<!-- page -->

## Worked Example: Auditing a Container Spec Before Deploy

Let's write a small Docker configuration auditor that checks for the three classic traps before a container ever starts on your VPS.

```python
def audit_container(spec: dict) -> list[str]:
    issues = []
    if spec.get("privileged", False):
        issues.append("privileged_mode")
    if "/var/run/docker.sock" in spec.get("volumes", []):
        issues.append("docker_socket_mounted")
    if spec.get("user", "root") in ("root", "0", ""):
        issues.append("runs_as_root")
    image = spec.get("image", "")
    if image.endswith(":latest") or (":" not in image and "@sha256:" not in image):
        issues.append("unpinned_image")
    return sorted(issues)

bad = {
    "image": "python:latest",
    "user": "root",
    "privileged": True,
    "volumes": ["/var/run/docker.sock:/var/run/docker.sock"],
}
good = {
    "image": "python:3.12-slim@sha256:abcdef123456",
    "user": "appuser",
    "privileged": False,
    "volumes": ["/srv/forms/data:/app/data"],
}

print("bad:", audit_container(bad))
print("good:", audit_container(good))
```

Output:
```text
bad: ['privileged_mode', 'runs_as_root', 'unpinned_image']
good: []
```

**Trace:** Look closely at `bad`: `"volumes"` had `"/var/run/docker.sock:/var/run/docker.sock"`, which is a host:container mount string rather than the exact string `"/var/run/docker.sock"` — notice how a naive `in` check missed the colon-separated mount! That is why real auditors check whether `"/var/run/docker.sock"` appears as a substring of any volume entry (which you will fix in Exercise 2). Meanwhile `good` pins a digest, runs as `appuser`, avoids `--privileged`, and mounts only its data folder.

<!-- page -->

## Safe Container Habits

Watch out: **Adding a normal Linux user to the `docker` group is equivalent to giving them passwordless `root` (`sudo`).** Never put an application service account in the `docker` group, and never bind-mount `/var/run/docker.sock` into a web-facing container.

## Key Points
- Containers share the host Linux kernel — treat them as defense-in-depth, not an impenetrable VM wall.
- **`/var/run/docker.sock` = host root:** never mount it into web apps or untrusted containers.
- Always run container apps as a non-root `USER` and avoid `--privileged`.
- Pin container images to specific tags or `@sha256:` digests — never `:latest` in production.