# Review

## Fact-check (fact-checker procedure, each claim against its cited source)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| 3,500+ fake repos; at least 3,560 repos, 350+ accounts, 220 lure families | Socket [1] | supported | |
| Lures: game cheats, emulators, trading bots, local AI tools | Socket [1], Help Net [2] | supported | |
| ~95% appeared in 22 hours on Nov 24-25 | Help Net [2] | supported | Secondary, reporting Socket |
| ZIP password "2026", keeps scanners out | Help Net [2] | supported | Socket "believes" this; wording "keeps scanners out" kept as stated purpose |
| "simply extracts the entire" .claude, .codex, .gemini | Socket [1] | supported | verbatim quote |
| Claude Code credentials in .claude/.credentials.json on Windows/Linux, macOS Keychain with file fallback | Claude Code docs [4] | supported | |
| Config directory holds settings and session history | Claude Code docs [4] | supported | "Each directory has its own settings, session history, and claude.ai login or API key" |
| Codex file storage puts access tokens in ~/.codex/auth.json, "treat it like a password" | Codex docs [5] | supported | |
| TrojanPony: 487 repos, trojanized skills, sideload same stealer | Dark Reading [3]; Socket [1] (same infrastructure) | supported | |
| Stolen GitHub tokens used to compromise repos, expose CI/CD secrets | Dark Reading [3] | supported | |
| One fake skill 175 -> 567 stars in a week | Dark Reading [3] | supported | |
| Codex cli_auth_credentials_store = "keyring" | Codex docs [5] | supported | |
| apiKeyHelper fetching short-lived token from vault | Claude Code docs [4] | supported | |
| Stars/forks/commits prove nothing; attacker generated all three | Socket [1], Help Net [2] | supported | |
| At least 2,446 downloads, not infections | Socket [1], Help Net [2] | supported | |
| "Days earlier" (Nov 26 vs Dec 7) | [1], [3] | supported | 11 days |
No unsupported claims remain. No contradictions between sources. One fix during review: removed invented-looking article titles from Sources (used descriptive titles).

## Checklist
- Accuracy: pass.
- Originality: pass. Own angle (agent config folders as credential stores) and own checklist; no copied text beyond short attributed quotes.
- Writing: pass. Hook first line, short paragraphs, 4 takeaways, question, 5 hashtags, 2,937 characters.
- Relevance: pass. AI agents, Claude Code, engineering security.
- Image: pass. 1920x1080 rendered locally; headline, subtitle, 4 chips and footer fit with no overlap.
- Sources: pass. Three primary (Socket, Claude Code docs, Codex docs) plus two secondary outlets.
