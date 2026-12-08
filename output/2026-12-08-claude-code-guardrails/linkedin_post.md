If you run Claude Code unattended in accept edits mode, a plain `mv` may now stop your job.

That is one of several guardrail changes in Claude Code 2.1.339 (December 7) and 2.1.340 (December 8). None of them are headline features, but they change how scripted and scheduled agent runs behave.

1. Accept edits mode now asks before every `mv`. The permission docs still list `mv` among the commands this mode approves automatically, so this is a real behaviour change. Headless, background and scheduled runs in that mode need an explicit allow rule such as `Bash(mv *)`.

2. Auto mode now blocks browser and simulator actions from MCP servers, such as Playwright clicks, when its safety check flags them, even if one of your rules allows them. An allow rule is no longer the last word for UI automation.

3. Auto mode's built-in, client-side safety check is ending. Claude Code now warns sessions that connect to Anthropic directly or through a gateway and don't get the server-side check that replaces it. It also warns about what will change for hooks that edit tool input.

The server-side check runs as part of the session's own model requests. Behind an LLM gateway, it only works if the gateway forwards the `anthropic-beta` header and the `safeguards` body field, and returns `safeguard_results` untouched. If the gateway strips them and the API stops accepting the fallback, you approve every action that auto mode would check.

What I would do this week:
- Grep your headless scripts and CI agents for accept edits mode and add the allow rules they need.
- Run `/status` in an auto mode session and check that the "Auto mode server" row says Enabled.
- If you own the gateway, test pass-through before the old check goes away.

Safety checks moving from the client to the server is a sensible direction. It also means your proxy is now part of your agent's safety story.

Which of these touches your setup first?

#ClaudeCode #AIAgents #DevTools #SoftwareEngineering #Automation

Sources:
1. Claude Code changelog (2.1.340, 2.1.339), Anthropic docs: https://code.claude.com/docs/en/changelog
2. anthropics/claude-code releases (v2.1.339), GitHub: https://github.com/anthropics/claude-code/releases
3. Permission modes, Claude Code docs: https://code.claude.com/docs/en/permission-modes
4. Auto mode classifier request charges, Claude Code docs: https://code.claude.com/docs/en/auto-mode-classifier-billing
5. Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans, Claude blog: https://claude.com/blog/auto-mode-default-in-claude-code
