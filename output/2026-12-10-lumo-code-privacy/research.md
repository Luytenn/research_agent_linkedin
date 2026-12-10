# Research: Proton Lumo Code (2026-12-10)

## Why this topic
Released today (2026-12-10, America/Lima). Not covered in memory/topics.md. Coding-agent privacy and auditability fit the AI Agents scope; distinct from earlier agent-security posts (credential scope, OAuth grants, revocation) because it is about what client-side privacy features protect.

## Facts (from sources)
- Proton blog, 2026-12-10, Eamonn Maguire: Lumo Code and Lumo API built for Proton's own teams, now public. Lumo Code is open source (licence not named on the page); macOS, Windows, Linux.
- Reads/edits code, runs commands and tests; Ctrl+R review of session changes with line comments.
- "It can only read and write inside the project folder you started it in."
- Permission modes: Plan (read-only), approve as it works, edits without per-change approval; permission rules can block actions such as pushing code.
- Signed activity record per session; `lumo verify` checks the record was not altered and files still match what Lumo left.
- Reads AGENTS.md or CLAUDE.md, memory files, Skills, hooks; `lumo insights`; MCP servers (Slack, Atlassian, GitHub, Sentry, Proton Mail); Agent Client Protocol (Zed); CLI/CI with JSON output.
- Hunting: monitors error trackers, dashboards, logs, failed CI runs, tickets; with fixes enabled, patch in a separate checkout, runs tests, opens draft GitLab merge request; never merges itself.
- Models: default Lumo 2.0 Max; Anthropic or OpenAI; local via Ollama or LM Studio. Third-party requests follow those providers' data policies.
- Privacy: requests encrypted on the computer before reaching European inference servers that keep no logs; saved sessions zero-access encrypted; privacy mode replaces emails, phone numbers, card numbers, API keys and custom terms with placeholders and restores them in the reply; optional on-device model detects names and places; privacy mode does not change third-party data handling.
- Lumo API: OpenAI-compatible (chat completions, streaming, vision, tool calling); keys with expiry and revocation. Pricing per 1M tokens: Lite $0.25/$1, Max $1.50/$5 (not used in post). Page inconsistent on Visionary credits ($5 vs $25), not used.
- No benchmarks on the launch page.
- Proton Lumo security model blog, 2026-12-05, Marc Dupont: per-request AES key encrypted with Lumo's public PGP key over TLS ("U2L", explicitly not conventional end-to-end); the LLM server holds the private key and decrypts to run inference; plaintext stays on that server, not logged or retained; history zero-access encrypted.

## Secondary
- CyberInsider, 2026-12-10, Bill Mann: same feature set; no licence or Lumo Code price named.
- Emergent, 2026-12-10: same; trust in no-logs/encryption claims depends on independent review of the code.
- Dev.to AI Daily Digest 2026-12-10 mentions a leaked internal memo and ZDNET skepticism; ZDNET blocked from this environment, memo unverified, not used.

## Opinions (mine, labelled in post)
- Tamper-evident session logs are the feature worth copying.
- Takeaways list (ask where prompts are decrypted, client-side redaction, drafts not merges).

## Inference to flag
- The security model post describes Lumo generally, not Lumo Code specifically. Post attributes it as "Proton's security write-up for Lumo"; the launch post says Lumo Code sends requests to the same European inference servers.
