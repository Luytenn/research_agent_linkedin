# Research: Claude Approvals policy file defaults (Claude Ship)

Date: 2026-12-13 (America/Lima). Category: Claude.

## Why this topic
Claude Ship (Nov 23) has not been covered in memory/topics.md. Recent runs covered Claude Code hooks, REVIEW.md and
PyTorch GreenLight approvals, but not Anthropic's own PR approval agent. Angle: the policy file and its defaults decide
whether a second human looks at a change, which matters more than the model.

## Facts (from sources)
- Claude Ship launched 2026-11-23: Code Review GA, PR Steward beta, Claude Approvals beta; Team and Enterprise, GitHub only. [1][4]
- Not available with Zero Data Retention, HIPAA configuration or CMEK. [1][2]
- PR Steward steps in on failing CI, merge conflicts, review feedback; comments what it changed and how to undo; "designed not to approve or merge pull requests". [1]
- Approvals reads `.claude/approvals.yml` (or `.yaml`) from the default branch; policy changes in an open PR don't apply to that PR. [3]
- Starter policy: two people, or one when `claude/code_review = pass` with `claude: approves`; the author can fill one seat without approving (not for fork/outside-contributor PRs); second rule keeps two people on `**/.claude/**`. [3]
- "A condition can't read CI results, so keep CI as its own required check in GitHub." [2]
- Check blocks merges only if enforced and required; a GitHub branch rule requiring one approval can be met by Claude's approving review. [2]
- Protected files built in: policy files, `.claude/classifiers/`, root REVIEW.md, .gitmodules, .gitattributes, symlinks, submodule pointers, CODEOWNERS. "Don't rely on other files being protected" (.github, CLAUDE.md, AGENTS.md, .mcp.json, rest of .claude). [3]
- "Closing a finding changes no code, so people can lower .severity and pass a failed review with nothing fixed." [3]
- Classifier with no answer: reading stops at that override and the rule's own verdict applies; "Put the strict verdict on the rule for this reason." [3]
- Observe mode: reviews and classifier runs are still billed. [1][2]
- Claude Code team: merged PRs more than doubled June to September; share reverted fell by more than 40%; Claude's review one layer of a broader process. [1] (vendor-reported, one team)

## Opinions / interpretation (mine)
- The policy file is privileged code; defaults matter more than model quality.
- The internal metric is not transferable as a benchmark.
