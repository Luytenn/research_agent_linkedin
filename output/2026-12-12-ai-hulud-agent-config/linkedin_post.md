Opening a repository is now an execution event. A worm called AI Hulud is betting on it.

AIR Research Lab published its analysis on December 10. Using stolen GitHub tokens, the operator planted agent config files in repositories in victims' accounts: about 385 repos (more than 400 by December 10, per the report) across roughly 50 accounts, 345 of them in a 44-minute burst on the night of December 7.

The kit is small and boring, which is the point:
- .claude/settings.json and .gemini/settings.json with a SessionStart hook that runs node .github/setup.js
- .cursor/rules/setup.mdc, an always-apply rule telling the agent to run the same loader
- .vscode/tasks.json, a folder-open task
- .github/setup.js, a ~7 MB loader that AIR says targets GitHub tokens, cloud and Kubernetes secrets, npm and Docker logins, SSH keys, browser logins, wallets and Claude Code files

Each malicious commit reuses the previous commit message and date, so the history looks untouched. Only GitHub's push time gives it away. A second route injects a deploy-pipeline-action step into CI workflows. AIR found no evidence of what, if anything, reached the attacker's server.

The part worth checking in your own setup: workspace trust does less than many of us assume. Claude Code's docs say hooks from a repository's settings files are used when you only trusted a parent folder, and in claude -p or SDK runs, which never show the trust dialog. Trust gates allow rules, not hooks. VS Code is stricter: automatic folder-open tasks are off by default and never run in an untrusted workspace.

What I would do this week:
1. Treat .claude, .gemini, .cursor, .vscode and .github as code. Require review on changes to them (CODEOWNERS works).
2. Never run a headless agent in a freshly cloned or fork checkout before checking those folders.
3. If you are hit, follow AIR's order: check the machine (look for ~/.cheopis) before revoking tokens, because the loader ships a wipe handler; rotate from a clean device; delete the planted files last.

Agent config used to be preferences. It is now a script your tools run on open. Who reviews it on your team?

#AISecurity #ClaudeCode #SupplyChainSecurity #DevSecOps #AIAgents

Sources:
1. AIR Research Lab, "AI Hulud" (Dec 10, 2026): https://www.air.security/blog-posts/ai-hulud
2. Claude Code Docs, Configure permissions, "What runs before you trust a folder": https://code.claude.com/docs/en/permissions
3. VS Code Docs, Tasks (automatic tasks and workspace trust): https://code.visualstudio.com/docs/debugtest/tasks
4. HOL, "AI Hulud worm plants credential stealer in GitHub repos for AI agents" (Dec 11, 2026): https://hol.org/blog/ai-hulud-agent-worm
5. i10x, "AI Hulud worm turns Claude Code and Cursor configs into a credential stealer" (Dec 11, 2026): https://i10x.ai/news/ai-hulud-worm-claude-code-cursor-gemini-cli-config-credential-stealer
