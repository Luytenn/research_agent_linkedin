A guardrail that the agent can rewrite is only a suggestion. Claude Code 2.1.346, released December 11, closes three of those gaps.

First, auto mode now checks Claude's edits to the scripts that your PreToolUse and PermissionRequest hooks run. Those hooks are where you can put your own allow and deny logic, and the docs are clear that command hooks run outside the sandbox with the same access you have. If the agent could quietly edit the script behind the hook, the hook would stop meaning much.

Second, the sandbox on macOS and Linux now keeps Claude Code's own program read-only. A sandboxed command can no longer change the tool that enforces its limits. The side effect is practical: if your project installs Claude Code or the Agent SDK as a dependency, run npm ci or update that package outside the sandbox.

Third, a breaking change on Linux: the sandbox now starts your system's bwrap and socat even if other copies come first on PATH. Those two programs are the sandbox, so a lookalike earlier on PATH should not get to stand in for them. If you really need other binaries, managed settings sandbox.bwrapPath and sandbox.socatPath pick them.

The pattern is the same in all three: the enforcement layer has to sit outside what the agent can write. Claude Code already applies this to configuration files. Sandboxed writes to .claude settings files, .mcp.json, .git/hooks and .git/config can fail even inside your project, and auto mode routes protected-path writes to its classifier.

Two caveats from the documentation are worth keeping in mind:
- Bash sandboxing is not a security boundary. Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it. For a hard limit, run Claude Code in a container or VM.
- A sandboxed command can still write parts of .git. Files planted there can run outside the sandbox the next time you, Claude Code or CI runs git.

A practical check for any agent setup:
- List everything that enforces your rules: hook scripts, the agent binary, sandbox helpers, git hooks, CI config.
- Confirm the agent cannot write any of them, and test it.
- Treat a guard the agent can edit as advice, not a control.

Which part of your agent's enforcement layer could the agent itself change today?

#ClaudeCode #AIAgents #AgentSecurity #DevSecOps #SoftwareEngineering

Sources:
1. Claude Code changelog, version 2.1.346 (Anthropic, 2026-12-11): https://code.claude.com/docs/en/changelog
2. Bash sandboxing overview (Claude Code docs): https://code.claude.com/docs/en/sandboxing
3. Bash sandboxing reference (Claude Code docs): https://code.claude.com/docs/en/sandbox-reference
4. Permission modes, auto mode and protected paths (Claude Code docs): https://code.claude.com/docs/en/permission-modes
