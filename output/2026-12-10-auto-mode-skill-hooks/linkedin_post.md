A skill's hooks can no longer approve tool calls for you in Claude Code auto mode.

Claude Code 2.1.345, released December 10, changed auto mode to ignore approvals from hooks of skills, commands and agents. Hooks in your settings files and in plugins can still approve.

Why this matters: a PreToolUse hook that returns "allow" skips the permission prompt. Skills can declare hooks in their frontmatter, and the docs say a project skill's hooks follow the same workspace trust rule as hooks in settings files, so they can run under claude -p in a folder you never trusted. A skill checked into a repository is content you pulled, not policy you wrote.

The new line: hooks in settings and plugins keep approval power; hooks attached to skills, commands and agents lose it in auto mode, the mode where nobody is watching each prompt. That covers personal skills too, not only repo ones. Note that project .claude/settings.json also arrives with a repo, and its hooks can still approve.

Two things did not change, per the current docs:
• Deny and ask rules are evaluated regardless of what a hook returns, and a hook that exits with code 2 blocks the call even when an allow rule matches.
• A skill's allowed-tools still pre-approves listed tools, also in a -p run in an untrusted folder; in auto mode the classifier can still block a listed Bash command. The docs tell you to review the allowed-tools of skills in a repo before running Claude Code there.

What I would do this week:
1. Run /hooks and check where each hook comes from. If you relied on a skill hook to auto-approve, say a lint or test command, move that hook to your user settings or a plugin's hooks/hooks.json (not a skill's frontmatter).
2. Keep guardrail hooks (deny, ask) where they help; the release note only mentions approvals.
3. Read the allowed-tools line of every skill a repo ships before letting an agent run there unattended.

The pattern is bigger than one tool: in an agent setup, ask which files can grant permissions, and review the ones that arrive with a git pull, project settings included.

Where do approval rules live in your agent setup today?

#ClaudeCode #AIAgents #DevSecOps #SoftwareEngineering #Automation

Sources:
1. Claude Code changelog, 2.1.345 (Dec 10, 2026): https://code.claude.com/docs/en/changelog
2. Hooks reference, PreToolUse decision control and hooks in skills and agents: https://code.claude.com/docs/en/hooks
3. Configure permissions, precedence among rules, hooks and mods: https://code.claude.com/docs/en/permissions
4. Skills, pre-approve tools for a skill: https://code.claude.com/docs/en/skills
5. Anthropic Engineering, How we built Claude Code auto mode (Mar 25, 2026): https://anthropic.com/engineering/claude-code-auto-mode
