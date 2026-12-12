# Research: AI Hulud, agent config files as a folder-open execution surface

Date (America/Lima): 2026-12-12
Category: AI Agents (security)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Closest prior items (2026-12-08 indirect prompt
injection campaign; 2026-12-09 ClickFix/OpenCode; 2026-12-11 Claude Code 2.1.346 guards) are different
mechanisms. This campaign abuses committed agent config (hooks, rules, tasks) rather than prompts, and
it is a fresh development (AIR report Dec 10, coverage Dec 11, still spreading at publication).

## Facts (from sources)
AIR Research Lab, "AI Hulud" (Dec 10, 2026; Shay Lempert, Ariel Shadkhan), primary:
- Stolen GitHub tokens used to plant files in repositories in victims' accounts; variant of Shai-Hulud.
- Planted: `.claude/settings.json` and `.gemini/settings.json` (SessionStart hook running `node .github/setup.js`),
  `.cursor/rules/setup.mdc` (always-apply rule, globs `**/*`), `.vscode/tasks.json` (folder-open task),
  `.github/setup.js` loader 6.9 to 7.5 MB. Windsurf, Aider, Copilot instructions, opencode named in loader but not seen planted.
- Dec 7, 01:41 to 02:25 UTC: 345 repos across 39 accounts (44 minutes); one account 123.
- About 385 repos (headline); more than 400 repos in about 50 accounts by Dec 10 (body). About a third operator-created.
- Commits reuse previous commit message and date; push time is the signal.
- Workflow route: public `deploy-pipeline-action` repo in victim account (424-byte composite action,
  `prep/index.js` ~7.5 MB), step injected into workflows, guesses `OPS_GITHUB_TOKEN`, `DEPLOY_PAT`; one token
  reached 14 repos of four owners in ~2.5 minutes.
- Loader targets GitHub tokens, AWS/Azure/GCP/Vault/Kubernetes secrets, npm/Docker logins, SSH keys,
  browser logins, wallets, Claude Code files. Token monitor with wipe handler (`rm -rf ~/`), linked to token
  revocation by earlier reports. Exfil to api.abra-cadabra[.]cfd and "Abra Teams Live" repos; ten found, all
  README-only; no evidence of what reached the server.
- IOCs: commit marker `DontRevokeOrItGoesBoom:`, `~/.cheopis/bun/`, `CHEOPIS_BUN_CACHE`.
- Response order: do not open in agents/editors; check machine before revoking; rotate from clean device; delete last.

Claude Code Docs, Configure permissions (fetched 2026-12-12), primary:
- "What runs before you trust a folder": hooks in settings files, env block, helper commands are "Used" both
  when you trusted only a parent folder and in `claude -p`/SDK runs (folder never trusted).
- `permissions.allow` and `additionalDirectories` from `.claude/settings.json` wait for the trust dialog.
- Trust dialog is shown in interactive terminal sessions, not in `claude -p` or SDK sessions.

VS Code Docs, Tasks (fetched 2026-12-12), primary:
- `runOn: folderOpen` runs the task when the folder opens; `task.allowAutomaticTasks` default "off";
  "Automatic tasks never run in an untrusted workspace, regardless of this setting."

HOL (Dec 11) and i10x (Dec 11), secondary: corroborate AIR counts and files; i10x found no vendor advisory
from Anthropic, Google, Cursor or Microsoft; HOL lists AIR's mitigation incl. treating config folders as code.

## Opinions / analysis (ours, labelled as such in the post)
- "Opening a repository is now an execution event" framing.
- Recommendations: CODEOWNERS review on config folders; do not run headless agents on fresh/fork checkouts
  before inspecting config. (AIR/HOL list "treat config folders as code"; CODEOWNERS is our suggestion.)

## Contradictions / caveats
- Repo count: AIR headline ~385 vs body >400 by Dec 10. Post states both.
- Exfiltration success unproven (AIR). Stated in post.
- Wipe-on-revocation attributed by AIR to earlier reports on the family; post says the loader "ships a wipe handler" (AIR: installs a token monitor with a wipe handler) and keeps AIR's order.
