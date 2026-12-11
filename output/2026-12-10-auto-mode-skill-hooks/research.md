# Research: Claude Code 2.1.345 auto mode ignores approvals from skill, command and agent hooks

Date: 2026-12-10 (America/Lima). Category: Claude.

## Why this topic
Released 2026-12-10, not covered in memory/topics.md. Previous Claude Code posts covered 2.1.339/2.1.340 guardrails (Dec 8), REVIEW.md (Dec 9), harness-audit (Dec 10); this is a distinct permission-model change.

## Facts (with source)
- 2.1.345 (Dec 10, 2026): "Changed auto mode to ignore approvals from hooks of skills, commands and agents; hooks in your settings and plugins can still approve." [1]
- Same release: resume failed/stopped workflows with `p` in /workflows; plan mode now lets Claude decide on Explore/Plan agents; /release-notes renamed /changelog. [1] (not used in post)
- PreToolUse `permissionDecision: "allow"` skips the permission prompt (except actions no mode auto-approves, network-path reads); precedence deny > defer > ask > allow; "ask" prompts are labelled [settings], [plugin:<name>] or [skill]. [2]
- Skill frontmatter can declare hooks; "Frontmatter hooks in a project skill follow the same workspace trust rule as hooks in settings files, so they can run under -p in a folder you haven't trusted." Project subagent frontmatter hooks need the trust dialog. [2][3]
- /hooks menu "labels each hook with where it comes from, such as user settings, project settings, local settings, a plugin, or the current session." [2]
- Deny and ask rules are evaluated regardless of a PreToolUse hook's answer; exit code 2 blocks before rules are evaluated, even over allow rules. [3]
- Skill `allowed-tools` applies "even in a -p run in a folder you've never trusted"; in auto mode the classifier can block a listed Bash/PowerShell command; docs advise reviewing allowed-tools of repo skills. [4]
- Auto mode: classifier reviews actions beyond request, unrecognized infra, hostile content; broad code-execution allow rules dropped on entry. [5] and permission-modes docs.

## Opinions / interpretation (marked in post)
- Framing: approval power moves to configuration owners (settings, plugins); repo-carried components lose it. Caveat kept: project .claude/settings.json also arrives with a repo and its hooks can still approve.
- Practical steps (audit /hooks, move approval hooks to user settings or plugin hooks/hooks.json, keep deny/ask guardrails, read allowed-tools) are the author's advice.

## Gaps
- Hooks/permissions reference pages fetched on Dec 10 did not yet describe the 2.1.345 change; the changelog is the only source for it.
- No third-party coverage found.
