Since Claude Code 2.1.341 (December 9), a sandboxed command can no longer read your SSH keys or cloud logins by default.

Until now, turning on the Bash sandbox limited writes and network access, but reads stayed broad. A September write-up from Classmethod showed that ~/.ssh and ~/.aws/credentials were still readable inside the sandbox, with no built-in deny list for credentials.

That list now exists. On macOS, Linux and WSL2, the sandbox hides ~/.ssh (except known_hosts, allowed_signers and public keys), ~/.aws, ~/.config/gcloud, ~/.azure, ~/.okta, ~/.vault-token, Terraform credentials, ~/.gnupg and Claude Code's own sign-in tokens.

Why it matters: Anthropic's own sandboxing write-up says sandboxing needs both filesystem and network isolation, because without network isolation a compromised agent could exfiltrate files such as SSH keys. Hiding the keys removes the most valuable target from a command the agent may run without asking.

It is a default, not a full credential vault. The docs say npm, GitHub CLI, Git over HTTPS, Docker and Kubernetes credentials stay readable. Environment variables, the macOS Keychain and API keys in ~/.claude.json are not covered. Native Windows runs commands unsandboxed. In Claude Desktop, hiding is paused for now, except with telemetry off or on third-party providers.

What I would check this week:
- If a sandboxed script needs one key, re-open just that path with sandbox.filesystem.allowRead instead of setting the preset to "none".
- Add your own entries with sandbox.credentials: deny ~/.kube or ~/.npmrc, and deny or mask tokens like GITHUB_TOKEN and NPM_TOKEN.
- Remember that Read, hooks and MCP servers sit outside the sandbox and follow permission rules instead.

Secure defaults matter most where agents run unattended. Which credential on your machine would you least want an agent to see?

#ClaudeCode #AIAgents #DevSecOps #SoftwareEngineering #Security

Sources:
1. Claude Code changelog, 2.1.341 (Dec 9, 2026): https://code.claude.com/docs/en/changelog
2. Claude Code docs, Sandboxing: https://code.claude.com/docs/en/sandboxing
3. Anthropic, Beyond permission prompts: making Claude Code more secure and autonomous: https://anthropic.com/engineering/claude-code-sandboxing
4. Classmethod, Claude Code's Bash sandbox: enabling it alone still lets credentials be read (Sep 18, 2026): https://dev.classmethod.jp/en/articles/claude-code-bash-sandbox-secure-config/
