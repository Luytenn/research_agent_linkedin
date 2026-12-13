# Review: 2026-12-13 AI Hulud and agent config files

## Fact-check (fact-checker method)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Dec 7, 44 minutes, 345 repositories | [1] | supported | 01:41 to 02:25 UTC, 39 accounts |
| .claude/settings.json among planted files | [1] | supported | 219 bytes, SessionStart hook |
| Published Dec 10 by AIR Security | [1] | supported | |
| Shai-Hulud variant, poisons agent config files | [1] | supported | |
| 7 MB loader at .github/setup.js | [1] | supported | 6.9 to 7.5 MB |
| Launchers: SessionStart hook in .claude and .gemini settings, Cursor always-apply rule, VS Code folder-open task | [1] | supported | |
| Commits reuse previous message and date | [1] | supported | |
| ~385 carrying files, 400+ across ~50 accounts by Dec 10 | [1] | supported | source itself inconsistent; both figures stated as AIR's |
| deploy-pipeline-action, 14 repos in ~2.5 minutes | [1] | supported | across four owners |
| Loader built to collect listed credentials incl. Claude Code files | [1] | supported | static analysis only |
| AIR did not run it, no evidence of exfiltration | [1] | supported | |
| Trust dialog in interactive terminal, not in claude -p / SDK | [2] | supported | verbatim |
| Settings-file hooks still used under -p/SDK in untrusted folder | [2] | supported | table row "Used" |
| --setting-sources user, --bare, --settings disableAllHooks; user-only setting not enough | [2] | supported | |
| Wipe on revocation per earlier reports, not confirmed by AIR | [1][4] | supported | |

No unsupported claims kept. Not claimed: which CI products run project hooks (no source).

## Checklist
- Factual accuracy: pass
- Originality: pass (own angle: headless agent runs and workspace trust, not just IOC list)
- Writing: pass (hook first, short paragraphs, numbered actions, 5 hashtags, 2,875 characters)
- Relevance: pass (AI agents, Claude Code, engineering automation/security)
- Image quality: pass (1920x1080, headline and two-line subtitle fit, 4 chips, footer readable; first render said 385+, re-rendered with 400+ to match "reached")
- Sources: pass (primary vendor research, two official docs pages, one secondary cross-check)
