# Research: Claude Code 2.1.341 sandbox hides saved credentials by default

Date: 2026-12-10 (America/Lima). Category: Claude.

## Topic selection
Claude Code was last covered on 2026-12-08 (2.1.339/2.1.340 guardrails) and 2026-12-09 (REVIEW.md). This is a different, new change shipped 2026-12-09 in 2.1.341: a security default that changes what sandboxed commands can read. Treated as a significant new development. Android blog posts from Dec 2-9 and recent GitHub changelog items were already covered or older.

## Facts (primary sources)
- 2.1.341 (Dec 9, 2026): "Changed sandboxed commands to no longer read saved SSH, cloud and similar logins by default; allow one with `sandbox.filesystem.allowRead`, or all with `sandbox.credentials.preset` set to `"none"`" [1]
- Desktop: "hiding saved logins is paused in Desktop, except with telemetry off, or on third-party providers where Claude Code's own settings turn on the sandbox"; Desktop admins set preset "none" in managed settings to keep access [1]
- Hidden by default on macOS, Linux, WSL2: ~/.ssh except known_hosts, allowed_signers and up to 100 *.pub; ~/.aws; ~/.config/gcloud; ~/.azure; ~/.okta; ~/.vault-token; ~/.terraform.d/credentials.tfrc.json and ~/.terraformrc; ~/.gnupg; Claude Code sign-in token files [2]
- Stay readable: npm, GitHub CLI, Git over HTTPS, Docker, Kubernetes credentials. Not covered: environment variables, macOS Keychain, API keys in ~/.claude.json [2]
- Custom: sandbox.credentials.files / envVars with mode deny or mask (mask = per-session placeholder the proxy swaps for the real value on allowed hosts) [2]
- Narrower read rule wins when allowRead/denyRead overlap [2]
- Native Windows runs commands unsandboxed; Seatbelt on macOS, bubblewrap on Linux/WSL2 [2]
- Read/Edit/Write/WebFetch/WebSearch follow permission rules, denyRead does not stop Read; hooks, MCP servers, status line run with full access [2]
- Sandboxed commands inherit environment variables unless credentials or CLAUDE_CODE_SUBPROCESS_ENV_SCRUB used [2]
- Anthropic engineering (Oct 20, 2025): effective sandboxing requires both filesystem and network isolation; without network isolation a compromised agent could exfiltrate SSH keys; 84% fewer permission prompts internally [3]
- Classmethod (Sep 18, 2026): before the change, reads permitted across the machine, ~/.ssh and ~/.aws/credentials readable, "no pre-prepared deny list for credentials"; recommended deny entries, env var denies (wildcards like AWS_* do nothing), mask with tlsTerminate [4]

## Opinions / interpretation (ours)
- Removing the highest-value files from auto-allowed commands is the right default for unattended agents.
- Prefer a narrow allowRead over preset "none".

## Not used
- 84% prompt reduction (older, internal number, not needed for the point).
- Classmethod's claim that some keys are ignored in repo settings (not verified against docs in this run).
