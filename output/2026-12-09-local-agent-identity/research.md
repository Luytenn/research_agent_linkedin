# Research: Microsoft governance for local coding agents (2026-12-09)

## Why this topic
Not covered in memory/topics.md in the last 30 days. Earlier agent-security drafts covered attackers (FBI ARTEX),
prompt injection and Google's token-misuse detector; none covered enterprise identity and endpoint controls for
local coding agents such as Claude Code and GitHub Copilot CLI. Microsoft's 2026-12-03 security roundup and
2026-12-07 trade coverage make it current. Avoided topics in flight elsewhere (ML Kit Decisions, Studio Stingray).

## Facts (from sources)
- Entra Agent ID (preview) "can be assigned to discovered local agents, starting with GitHub Copilot CLI and
  Claude Code." [1]
- Intune, now in public preview, uses its app inventory and Microsoft Agent 365 to discover local agents and can
  apply software compliance policy to mark devices running specific unapproved agents noncompliant, letting
  Conditional Access restrict them. [1][2]
- For approved agents detected by Defender, Intune can set file and network boundaries through Microsoft
  Execution Containers (MXC). [1] MXC is GA on Windows 11; "Windows enforces the configured execution boundary
  independently of the agent"; initial coverage "beginning with GitHub Copilot CLI and OpenAI Codex CLI". [2]
- Defender: "Local AI agent runtime protection on Windows is generally available for supported agents"; Audit or
  Block mode; Block attempts to stop supported malicious instructions and risky actions. [1] Supported agents
  include Claude Code, Codex CLI and GitHub Copilot CLI. [2]
- Intune compliance preview limits: only Win32/Store host apps appear in inventory; editor extensions, npm
  packages and standalone executables can't be selected; "Coverage depends on the agent, host app, platform, and
  available signals." [2]
- Entra Agent ID supports local agents as OAuth public clients via authorization code flow with PKCE, without a
  stored client credential (preview). [3]
- Agent sign-ins use the agentSignIn event type; audit entries carry agentType (value other than notAgentic means
  agent involvement) and blueprintId. [4]
- Global Secure Access MCP firewall (preview): allow/block MCP servers, tools, resources, prompts; only remote
  servers inspected, local MCP servers not visible; streamable HTTP and SSE only, no stdio; TLS inspection
  required; JSON-RPC batches not inspected. [5]

## Context / secondary
- ComplexDiscovery (2026-12-07) summarises the same roundup and notes Entra log retention of 7 days free / 30 days
  paid. Retention not used in the post (not re-verified on the primary page). [6]

## Opinions (not used as facts)
- Takeaways in the post (least privilege in the agent's own permission settings, partial coverage) are the
  author's reasoning from the documented limits.
