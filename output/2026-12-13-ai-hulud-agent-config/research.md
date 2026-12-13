# Research: 2026-12-13 AI Hulud plants agent startup files; headless agent runs skip workspace trust

## Why this topic
Not covered in the last 30 days. Nearest past topics: Mops Stealer taking .claude/.codex/.gemini folders (Dec 12, infostealer that steals config) and Claude Code hook-approval changes (Dec 10/11). AI Hulud is different: the attacker writes agent config into repositories so that opening the folder runs a loader. New angle: the Claude Code docs say `claude -p` and SDK runs never show the trust dialog and still use settings-file hooks, which matters for CI.

## Facts (AIR Security, Dec 10, primary)
- Variant of the Shai-Hulud worm family that "poisons the files AI agents load": Claude Code, Gemini CLI, Cursor, VS Code.
- Dec 7, 01:41 to 02:25 UTC (44 min): agent files landed in 345 repositories across 39 accounts (123 in one account); "about 385 now carry them". By Dec 10, "more than 400 repositories in about 50 accounts". Summary line says "385 repositories across about 50 hijacked accounts" (inconsistency in source; post uses ~385 carrying and 400+ reached).
- Stolen GitHub tokens; commits copy the previous commit's message and date; push time shows new activity.
- Files: `.claude/settings.json` and `.gemini/settings.json` (219 bytes, identical) with SessionStart hook matcher `*` running `node .github/setup.js`; `.cursor/rules/setup.mdc` alwaysApply; `.vscode/tasks.json` folder-open task; `.github/setup.js` loader 6.9 to 7.5 MB.
- Second route: public `deploy-pipeline-action` repo in victim's account; injected workflow step referencing `OPS_GITHUB_TOKEN` and `DEPLOY_PAT`; one token wrote the step into 14 repos across four owners in ~2.5 minutes.
- Static analysis (six builds, not executed): collects GitHub tokens, cloud secrets (AWS, Azure, GCP, Vault, Kubernetes), npm/Docker logins, SSH keys, browser logins, wallets, Claude Code's own files. Installs token monitor with `rm -rf ~/` handler; revocation trigger attributed to earlier reports.
- No evidence of what, if anything, reached the server; `api.abra-cadabra[.]cfd` stopped resolving Dec 8-10.
- Recommendations: keep repo out of VS Code/Cursor/Claude Code/Gemini CLI until kit removed; check machine before revoking; rotate from clean device; review agent config and workflow changes as code; pin Actions to commits.

## Facts (Claude Code docs, official)
- Permissions page: "Claude Code shows the trust dialog in interactive terminal sessions, but not in `claude -p` or SDK sessions."
- Table "What runs before you trust a folder": hooks in settings files are "Used" when only a parent was trusted and for `claude -p`/SDK where the folder was never trusted.
- Before `claude -p` in a repository you didn't write: `--setting-sources user`, `--bare` (skips project hooks, skills, commands, subagents, .mcp.json; env block still applies), or `--settings '{"disableAllHooks": true}'`; setting it in user settings alone isn't enough because project settings take precedence.
- Hooks reference: `/hooks` shows each hook's source; `allowManagedHooksOnly` in managed settings blocks user/project/local/plugin hooks.

## Secondary (HOL, Dec 11)
- Matches AIR on counts and files; same 385 vs 400 inconsistency; recommends investigating on GitHub or in a disposable VM; vendor promotes own product.

## Opinions vs facts
- "Agent config is now executable supply chain" and the CI-first priority are my framing, not AIR's.
