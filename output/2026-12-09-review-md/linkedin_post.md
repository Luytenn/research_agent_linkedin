Your AI code reviewer reads its rules from a file. So who gets to edit that file?

Claude Code's answer is REVIEW.md, and the design choice behind it is the interesting part.

REVIEW.md sits at the repository root and holds review-only instructions, separate from CLAUDE.md, which carries project context for every task. Among the uses Anthropic's docs list: redefine what "Important" means for your repo, cap the number of nits, list paths and finding types to skip (generated code, lockfiles, anything CI already enforces), and add checks you always want, such as "new API routes have an integration test".

The part worth copying: Code Review reads REVIEW.md from the base or default branch, never from the pull request's own changes. A PR cannot quietly add "do not report anything under auth/" and get a lighter review of itself. Instructions that lower severity, exclude paths or cap nits are honored from the root file only when it is read from a protected default branch. Subfolder REVIEW.md files, which add checks for changes under that folder, also need branch protection.

It is not only for the managed GitHub service. The local /code-review command follows the root REVIEW.md from your origin's default branch (Claude Code v2.1.333+) and, when you review a commit range or omit the target, subfolder files for committed changes too (v2.1.334+). The Dec 9 release (v2.1.341) fixed /code-review not following a repository's REVIEW.md in cloud sessions.

A few limits to know:
- Subfolder files are skipped inside folders with exact names like tests, fixtures, examples, generated, vendor or node_modules.
- On a protected branch, the root file can include up to eight other root-level files with an @ line, 150,000 bytes combined.
- An included skill contributes only its SKILL.md body, and the whole file must stay within 30,000 bytes.

Practical takeaway: treat review rules like CI config. Keep them on a protected branch, change them through a reviewed PR, and write exclusions narrowly, because every "do not report" is a blind spot you chose.

How does your team stop a change from editing the rules that review it?

#ClaudeCode #CodeReview #AIAgents #SoftwareEngineering #DevOps

Sources:
1. Customize Code Review (Claude Code docs): https://code.claude.com/docs/en/code-review-customize
2. Review locally with /code-review (Claude Code docs): https://code.claude.com/docs/en/code-review-local
3. Code Review overview (Claude Code docs): https://code.claude.com/docs/en/code-review
4. Claude Code changelog: https://code.claude.com/docs/en/changelog
