# Review: 2026-12-09 Microsoft governance for local coding agents

## Fact-check (fact-checker agent procedure)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Entra Agent ID (preview) assignable to local agents, starting with Copilot CLI and Claude Code | [1] | supported | quoted |
| Agent sign-ins/audit entries tagged as agentic | [4] | supported | agentSignIn, agentType |
| Intune public preview discovers local agents via app inventory + Agent 365, marks devices noncompliant for CA | [1][2] | supported | |
| MXC GA on Windows 11, enforced by Windows independently of agent, starting with Copilot CLI and Codex CLI | [1][2] | supported | |
| Defender runtime protection GA on Windows for supported agents, Audit/Block | [1] | supported | |
| MCP firewall preview: allow/block remote servers, tools, resources, prompts | [5] | supported | |
| MCP firewall: remote only, streamable HTTP/SSE, TLS inspection required, no stdio | [5] | supported | |
| Intune preview matches Win32/Store apps, not npm/extensions/executables | [2] | supported | |
| Local agents as OAuth public clients, auth code + PKCE, no stored secret | [3] | supported | |
| Log retention 7/30 days | [6] | not used | secondary only |
No numbers without a source. No contradicted claims used.

## Checks
- Accuracy: pass
- Originality: pass (own synthesis across five Microsoft sources, own takeaways)
- Writing: pass (hook first line, short paragraphs, 2,905 characters incl. sources, 5 hashtags)
- Relevance: pass (AI agents, Claude Code, engineering automation/security)
- Image: pass. 1920x1080, headline and two-line subtitle fit; four of five hashtag chips shown (renderer drops what doesn't fit), footer readable.
- Sources: pass (1 official blog, 1 official community blog, 3 official docs)

Result: ready as draft.
