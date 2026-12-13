In 44 minutes on December 7, a worm planted AI agent config files in 345 GitHub repositories. One of them was .claude/settings.json.

AIR Security published its analysis of "AI Hulud" on December 10. It is a variant of the Shai-Hulud worm, and instead of poisoning packages it poisons the config files AI coding tools load when you open a folder. Using stolen GitHub tokens, it pushed a 7 MB loader to .github/setup.js in repositories its victims already owned, plus four small launchers:

- a SessionStart hook in .claude/settings.json and .gemini/settings.json
- an always-apply Cursor rule
- a VS Code folder-open task

Commits reuse the previous commit's message and date, so the history looks quiet. AIR counts about 385 repositories carrying the files and more than 400 across about 50 accounts by December 10. It also saw a second route: a public "deploy-pipeline-action" repository created in the victim's account and a step injected into workflows, in one case 14 repositories in about two and a half minutes.

Static analysis of the loader shows it is built to collect GitHub, cloud, npm, Docker and SSH credentials, browser logins, wallets and Claude Code's own files. AIR did not run it and found no evidence of what, if anything, reached the attacker's server.

The part I would check first is not the IDE. Claude Code asks you to trust a new folder in an interactive terminal session. Its permissions docs are explicit that claude -p and SDK runs never show that dialog, and that hooks in a repository's settings files are still used there. A CI job or script that runs an agent on a checkout it did not write runs that repository's SessionStart hook.

What I would do this week:
1. Review .claude/, .gemini/, .cursor/rules, .vscode/tasks.json and .github/workflows changes as code, and compare push times with commit dates.
2. For headless runs on code you did not write, pass --setting-sources user or --bare, or --settings '{"disableAllHooks": true}'. The docs warn that setting this only in user settings is not enough, because project settings can switch it back.
3. If you find the kit, check the machine before revoking the token. Earlier reports say the loader wipes the home folder on revocation; AIR cites that rather than confirming it.

Agent config is now executable supply chain. Who reviews those folders in your pull requests today?

#AIAgents #ClaudeCode #SupplyChainSecurity #GitHubSecurity #DevSecOps

Sources:
1. AIR Security, "AI Hulud" (Dec 10, 2026): https://www.air.security/blog-posts/ai-hulud
2. Claude Code docs, Configure permissions: project allow rules and workspace trust: https://code.claude.com/docs/en/permissions
3. Claude Code docs, Hooks reference: https://code.claude.com/docs/en/hooks
4. HOL, "AI Hulud worm plants credential stealer in GitHub repos for AI agents" (Dec 11, 2026): https://hol.org/blog/ai-hulud-agent-worm
