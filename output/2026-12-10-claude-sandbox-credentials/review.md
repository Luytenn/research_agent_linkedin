# Review

## Fact-check (fact-checker agent definition, applied in-run)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| 2.1.341 on Dec 9: sandboxed commands no longer read saved SSH, cloud and similar logins by default | [1] | supported | verbatim changelog |
| Before: reads broad; Classmethod (Sept) showed ~/.ssh and ~/.aws/credentials readable, no built-in deny list | [4] | supported | |
| Hidden list (ssh except known_hosts/allowed_signers/pub, aws, gcloud, azure, okta, vault-token, Terraform, gnupg, Claude sign-in tokens) on macOS/Linux/WSL2 | [2] | supported | table in docs |
| Anthropic: both filesystem and network isolation needed; without network isolation a compromised agent could exfiltrate SSH keys | [3] | supported | |
| npm, GitHub CLI, Git over HTTPS, Docker, Kubernetes stay readable; env vars, Keychain, ~/.claude.json API keys not covered | [2] | supported | |
| Native Windows runs commands unsandboxed | [2] | supported | |
| Desktop: hiding paused except with telemetry off or third-party providers | [1] | supported | |
| Re-open one path with allowRead; preset "none" turns all off | [1][2] | supported | |
| sandbox.credentials can deny files (~/.kube, ~/.npmrc) and deny/mask env vars (GITHUB_TOKEN, NPM_TOKEN) | [2] | supported | docs example uses these exact entries |
| Read, hooks, MCP servers outside the sandbox | [2] | supported | Read follows permission rules; hooks/MCP full access |

Rewording: Desktop line first said "most setups" (inference), changed to the changelog's exact exceptions. Exfiltration claim narrowed to "without network isolation".

## Checklist
- Accuracy: pass. Every claim traced to Anthropic primary pages; Classmethod used only for the before-state.
- Originality: pass. Own framing (default, not a vault; narrow allowRead over "none"; checklist).
- Writing: pass. Hook first line, short paragraphs, 3 bullets, question, 5 hashtags, 2,434 characters.
- Relevance: pass. Claude Code / AI agent security.
- Image quality: pass. 1920x1080 rendered locally, opened and checked: headline 2 lines, subtitle fits, 4 of 5 chips shown, footer legible, no overlap.
- Sources: pass. 3 primary (Anthropic), 1 reputable secondary.

## Publishing
- Facebook: `publish_facebook.py --publish` ran once, exit 1: Graph API HTTP 400 OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
