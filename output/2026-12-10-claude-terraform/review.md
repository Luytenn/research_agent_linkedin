# Review

## Fact-check (fact-checker agent definition, applied in-run)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Beta launched December 3, source anthropics/anthropic | [1][2] | supported | |
| Terraform 1.11+ and ant CLI for sign-in | [2] | supported | |
| Org resources: workspaces, service accounts, WIF issuers, federation rules | [1] | supported | |
| Managed Agents resources: agents, environments, vaults, skills | [1] | supported | |
| Bedrock: agents, memory stores, memories | [1][3] | supported | |
| Every apply that changes an agent publishes a new version; session naming a version stays on it | [2][3] | supported | |
| State holds system prompts, custom tool schemas, memory content, skill files in plain text; plan shows them in CI logs / PR comments | [3] | supported | "inline skill files" = docs' "skill files written as content" |
| sensitive hides from plan, not state | [3] | supported | |
| Only vault credential secrets and deployment GitHub token are write-only | [3] | supported | Docs list these as the exceptions |
| Remote state encrypted, versioned, access-logged, pipeline-only; saved plans as secrets | [4] | supported | |
| ephemeral variables; rotate via _wo_version | [3][4] | supported | |
| Commit lock file; some breaking changes in a minor release | [3][4] | supported | |
| Other source addresses could read credentials | [2] | supported | |
| Deletion protection default true; destroying an agent archives it and its deployments permanently | [3] | supported | |
| Scheduled plan and plan -refresh-only for drift | [4] | supported | |

Dropped: i10x resource/data-source counts (author's own count, not from Anthropic); Registry version 0.1.0 (Registry page not readable, secondary only).

## Checklist
- Accuracy: pass. Every claim traced to Anthropic docs.
- Originality: pass. Own framing (prompt review loop vs plaintext state), day-one checklist is original synthesis.
- Writing: pass. Hook first line, short paragraphs, 5 bullets, question, 6 hashtags, 2,972 characters (under 3,000).
- Relevance: pass. Claude / engineering automation.
- Image quality: pass. 1920x1080, rendered locally, opened and checked: headline and subtitle fit; 4 of 5 chips shown (script drops overflow), footer legible.
- Sources: pass. 4 primary + 1 secondary in post, 1 extra cross-check.
