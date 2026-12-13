An infostealer spread through 3,500+ fake GitHub repos now copies three folders by name: .claude, .codex and .gemini.

Socket (Dec 7) traced Mops Stealer across at least 3,560 repos, 350+ accounts and 220 lure families: game cheats, emulators, trading bots and "local AI tools". About 95% appeared in 22 hours on Nov 24-25. The ZIP is password-protected ("2026"), which keeps scanners out. Inside, a Windows installer that, besides browser data and wallets, "simply extracts the entire" %USERPROFILE%\.claude, .codex and .gemini folders.

Why those folders? Because that is where your agent keeps its login. Claude Code's docs say credentials live in .claude/.credentials.json on Windows and Linux (macOS uses the Keychain, with a file fallback when the Keychain refuses the write). The same config directory holds your settings and session history. Codex's docs say file storage puts access tokens in ~/.codex/auth.json and tell you to "treat it like a password".

This is not the first round. Days earlier, AIR Security's TrojanPony report (via Dark Reading, Nov 30) found 487 repos shipping trojanized coding-agent skills that sideload the same stealer. Stolen GitHub tokens were then used to compromise repositories and expose CI/CD secrets. One fake skill went from 175 to 567 stars in a week.

The lesson I take: your coding agent's home folder is now a credential store, and attackers have noticed.

What I would do this week:
• Move agent logins into the OS credential store where the tool supports it (Codex: cli_auth_credentials_store = "keyring"; on macOS, check Claude Code is actually using the Keychain).
• For unattended work, prefer short-lived credentials, e.g. an apiKeyHelper script fetching a token from your vault, over a static key on disk.
• Treat skills like dependencies: pin versions, review before install, mirror the ones you trust. Stars, forks and fresh commits prove nothing; the attacker generated all three.
• If anyone on the team ran a password-protected "tool" download, sign out of every agent, rotate API keys and GitHub tokens, then sign in again from a clean machine.

GitHub counters showed at least 2,446 downloads; that is not a count of infections.

Has your team inventoried which agent credentials sit in plain files on developer laptops?

#AIAgents #ClaudeCode #DevSecOps #SupplyChainSecurity #GitHub

Sources:
1. Socket Threat Research, Mops Stealer on GitHub (Dec 7, 2026): https://socket.dev/blog/github-mops-stealer
2. Help Net Security, Mops Stealer GitHub campaign (Dec 9, 2026): https://www.helpnetsecurity.com/2026/12/09/github-infostealer-campaign-mops-stealer/
3. Dark Reading, 'TrojanPony' Targets AI Coding Tools (Nov 30, 2026): https://darkreading.com/application-security/trojanpony-ai-coding-tools-malware-400-repos
4. Claude Code docs, Authentication: https://code.claude.com/docs/en/authentication
5. Codex docs, Authentication: https://learn.chatgpt.com/docs/auth
