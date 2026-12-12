# Research: Claude Code 2.1.346 keeps the enforcement layer out of the agent's reach

Date (America/Lima): 2026-12-11. Category: Claude.

## Why this topic
Claude Code 2.1.346 shipped on 2026-12-11. Earlier posts covered 2.1.339/2.1.340 guardrails (Dec 8), skill-hook approvals in 2.1.345 (Dec 10) and sandbox credential hiding in 2.1.341; none covered this release's changes, which protect hook scripts, Claude Code's own program and the Linux sandbox helpers.

## Facts (from sources)
- 2.1.346 (Dec 11): auto mode now checks Claude's edits to scripts that PreToolUse and PermissionRequest hooks run. [changelog]
- 2.1.346: the sandbox on macOS and Linux keeps Claude Code's own program read-only; projects that install Claude Code or the Agent SDK should run `npm ci` or update that package outside the sandbox. [changelog]
- 2.1.346, Linux (breaking): the sandbox starts the system's `bwrap` and `socat` even if others come first on PATH; managed `sandbox.bwrapPath` and `sandbox.socatPath` pick others. [changelog]
- 2.1.346 also: `sandbox.allowNewRepositories` on macOS (clone/create repos inside the project), `claude mcp get` hides secret header and env values (`[REDACTED]`), Linux sandboxed writes to hidden ~/.ssh, ~/.aws, ~/.okta now fail with an error instead of silently being lost. [changelog]
- Command hooks and local MCP servers run outside the sandbox with the same access as the user. [sandboxing overview, sandbox reference]
- "Bash sandboxing isn't a security boundary": anyone who can choose the commands Claude runs, e.g. via a malicious repository, can get around it; use a container or VM to limit Claude Code itself. [sandboxing overview]
- Sandboxed writes to .claude settings files, .mcp.json, .git/hooks, .git/config, .zshrc, .vscode, .idea and most of ~/.claude can fail even inside working directories. [sandbox reference]
- A sandboxed command can write parts of .git; planted files can make git write files or run programs outside the sandbox later (you, Claude Code or CI). Mitigation: auto mode with regular permissions sandbox mode, or denyWrite on .git. [sandbox reference]
- Auto mode: protected paths (.claude with exceptions, .mcp.json, .claude.json) are routed to the classifier; permissions.allow rules don't pre-approve protected-path writes. [permission modes]
- Hooks docs: PreToolUse can block a tool call; a timed-out PreToolUse hook generally doesn't block, "don't count on a stalled hook to act as a gate". [hooks docs, read for context, not cited in post]

## Opinions / interpretation (author)
- "A guardrail the agent can rewrite is only a suggestion" and the checklist (inventory enforcement layer, confirm agent can't write it) are the author's framing, consistent with the docs' guidance.
- Why the PATH change matters (a lookalike earlier on PATH should not stand in for the sandbox) is interpretation of the changelog line; Anthropic gives no rationale.

## Not found
- No Anthropic statement on the reason or a specific incident behind these changes. Not claimed.
