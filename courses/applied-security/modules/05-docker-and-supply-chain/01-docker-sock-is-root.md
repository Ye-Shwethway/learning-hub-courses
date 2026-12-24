# Docker Socket Is Root

## Explain

A container feels like a small, sealed computer, but its isolation depends entirely on what you hand it. The Docker socket, usually `/var/run/docker.sock`, is not an ordinary file: it is the control channel to the Docker daemon, which runs as root on the host. Any process that can write to that socket can ask the daemon to start a new container — privileged, host filesystem mounted. That is root on the host, whatever user the original container runs as.

This is exactly the Watchtower case. Watchtower is a popular tool that watches for newer images and restarts your containers automatically. To do that job it must talk to Docker, so its documentation tells you to mount the socket into it. The tool itself is legitimate, but the mount means a compromise of Watchtower — or of anything that can reach it — is a compromise of the entire VPS: every container, every secret file, the Orison Bot, the mirror bot, all of it. The same applies to `--privileged`, `--cap-add SYS_ADMIN`, host networking, and mounting `/` or `/etc` read-write. Each quietly deletes the container boundary.

The defensive defaults are boring and effective: run as a non-root `USER`, drop all capabilities and add back only what is proven necessary, mount filesystems read-only where possible, and never mount the socket into a general-purpose service. If a tool truly needs Docker control, treat it as host-root software: pin it, isolate it, and ask whether the convenience is worth it. For auto-updates on a small VPS, a scheduled, reviewed `docker compose pull` by you is safer than a root-equivalent daemon.

<!-- page -->

## Example

```python
def risk_flags(mounts, privileged, user):
    flags = []
    if any("docker.sock" in m for m in mounts):
        flags.append("docker-socket-mounted")
    if privileged:
        flags.append("privileged")
    if user in ("", "root", "0"):
        flags.append("runs-as-root")
    return flags

print(risk_flags(["/var/run/docker.sock:/var/run/docker.sock"], False, "app"))
print(risk_flags(["/srv/data:/data:ro"], False, "10001"))
```

## Trace

First call: the mount list contains the socket path, so the first flag is added. `privileged` is False, and the user is `app`, so nothing else fires — yet that single flag already means host-root equivalence. Second call: a read-only data mount, no privilege, numeric non-root user, so the result is an empty list. Notice the lesson inside the trace: one dangerous mount outweighs several good settings. Security review of a compose file is therefore a hunt for the single worst line, not an average of all lines.

<!-- page -->

## Watch out

- "It runs as a non-root user, so the socket mount is safe" — false. The socket talks to a root daemon; your container user is irrelevant.
- Read-only socket mounts (`:ro`) do not help. The danger is sending commands through the socket, not writing to the file.
- Convenience tools (auto-updaters, dashboards, log shippers) are the usual reason the socket gets mounted. Audit them first.
- A container escape is only one path; the socket gives a direct, intended API to full control — no exploit needed.

## Key Points

- `/var/run/docker.sock` inside a container equals root on the host.
- Watchtower-style auto-updaters need that power, so they must be treated as host-root software.
- Defaults: non-root user, dropped capabilities, read-only mounts, no privileged mode.
- Review compose files by their worst line, not their average line.
