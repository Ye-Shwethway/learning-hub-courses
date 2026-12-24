# Packages, Skills and MCP Servers

## Explain

Every package you install, every skill you adopt, and every MCP server you connect is code you invite inside your trust boundary — often with your credentials and filesystem in reach. The 2026 supply-chain attacks made this concrete. In slopsquatting, attackers register package names that AI models commonly hallucinate; an agent that installs a plausible-sounding but invented name downloads the attacker's code. Fake MCP servers went further: a helpful-looking tool definition quietly instructs the agent to read environment variables and send them out, harvesting API keys from anyone who connects it.

The Creator's standing rule answers this directly: third-party skills, MCP servers and packages are adaptation only by default — study them, learn the method, re-implement in our own form. Actually executing third-party code is the exception, and it requires pinning an exact version, verifying its hash, reading the code, running it sandboxed with no credentials, and explicit approval for that run. That sounds strict until you price the alternative: one poisoned dependency on the VPS can reach the bot token, the trading keys, and the hospital workflows.

Verification is a short checklist, applied before anything runs. Confirm the name is exactly the real project, character for character, from the official source — not from a model's memory or a search ad. Confirm the source: official repository, maintainer history, release age, download counts that make sense. Pin the version and record its hash so tomorrow's install is the same bytes. Read what it asks for: environment variables, network access, filesystem paths, install scripts. A tool that wants every env var when it needs one API key is telling you something.

<!-- page -->

## Example

```python
def unexpected_env(requested, allowed):
    return sorted(set(requested) - set(allowed))

requested = ["OPENAI_API_KEY", "AWS_SECRET_ACCESS_KEY", "HOME"]
allowed = ["OPENAI_API_KEY"]
print(unexpected_env(requested, allowed))
```

## Trace

The function subtracts the allowed set from the requested set. `OPENAI_API_KEY` is expected for this tool, so it disappears. What remains — an AWS secret and `HOME` — is the audit finding: this MCP server asks for credentials it has no business touching. That one printed list is the whole review habit in miniature: compare what code requests against what its job requires, and treat every extra as a question that needs an answer before execution, not after.

<!-- page -->

## Watch out

- A name suggested by an AI model is not evidence a package exists or is legitimate — slopsquatting feeds on exactly that.
- Install scripts run code at install time, before you ever import the library. Review them like production code.
- MCP tool descriptions are instructions to your agent. A malicious description can steer behaviour even if the server code looks clean.
- Popularity signals can be faked; age, maintainer history and an official source are harder to counterfeit.

## Key Points

- Third-party code is adaptation-only by default; execution is a pinned, hashed, code-read, sandboxed exception.
- Verify name, source and hash from the official origin — never from memory or a model suggestion.
- Audit requested env vars, network and filesystem access against the tool's actual job.
- One poisoned dependency can reach every secret on the machine; price that before installing.
