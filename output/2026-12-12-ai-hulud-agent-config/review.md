# Review

## Fact-check (fact-checker procedure, each claim against its cited source)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| AIR published Dec 10 | AIR | supported | |
| Stolen GitHub tokens, files planted in victims' accounts | AIR | supported | Changed "repos victims already own" to "in victims' accounts" since ~1/3 were operator-created |
| ~385 repos; >400 by Dec 10; ~50 accounts | AIR | supported | Headline/body mismatch disclosed in post |
| 345 repos in 44-minute burst, night of Dec 7 | AIR (01:41-02:25 UTC) | supported | |
| .claude/.gemini settings SessionStart hook runs node .github/setup.js | AIR | supported | |
| .cursor/rules/setup.mdc always-apply rule | AIR | supported | |
| .vscode/tasks.json folder-open task | AIR (IOCs) | supported | |
| ~7 MB loader (6.9-7.5 MB) and target list | AIR | supported | Static analysis, AIR did not run it |
| Commits reuse prior message and date; push time reveals | AIR | supported | |
| deploy-pipeline-action CI route | AIR | supported | |
| No evidence of what reached server | AIR | supported | |
| Hooks used when only parent trusted and in claude -p/SDK | Claude Code permissions docs table | supported | |
| Trust gates allow rules (not hooks) | Claude Code permissions docs | supported | Also additionalDirectories; simplified |
| VS Code automatic tasks off by default, never in untrusted workspace | VS Code tasks docs | supported | Default "off" with one-time prompt |
| Response order (check ~/.cheopis before revoking, rotate from clean device, delete last) | AIR | supported | |
| Wipe handler | AIR | supported | AIR: linked to revocation by earlier reports |
| CODEOWNERS / headless-checkout advice | n/a | opinion | Framed as "What I would do" |
No unsupported claims remain. One wording fix applied (victims' ownership). No contradictions beyond the count mismatch, which is disclosed.

## Checklist
- Accuracy: pass. All facts from AIR primary report or official docs; secondary outlets only corroborate.
- Originality: pass. Own angle (workspace trust does not gate hooks in headless/parent-trusted runs) not in coverage read.
- Writing: pass. Hook first line, short paragraphs, file list, 3 actions, question, 5 hashtags, 2,874 characters.
- Relevance: pass. AI coding agents, Claude Code, engineering security.
- Image: pass. 1920x1080 rendered locally; headline, subtitle, 4 chips, footer fit without overlap.
- Sources: pass. Three primary (AIR, Claude Code docs, VS Code docs) plus two secondary.
