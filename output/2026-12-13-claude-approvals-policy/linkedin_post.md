Claude can now approve your pull requests. Who approves the file that tells it when?

On Nov 23 Anthropic launched Claude Ship for GitHub repos on Team and Enterprise plans: Code Review (GA), PR Steward (beta), which steps in on failing CI, merge conflicts and review feedback, and Claude Approvals (beta). Approvals is a check that reads .claude/approvals.yml and decides how many people a change needs and whether Claude may approve.

I read the policy reference. The interesting part is the defaults, not the model.

The starter policy asks for two people, or one when Claude's review passes, and the author can fill a seat without approving. So once enforced, if Code Review passes, the author's own seat meets the rule and Claude posts the approval. No second human has to look (files under .claude/ still need two).

Before you enforce:

- A rule condition cannot read CI results. Keep CI as its own required check in GitHub.
- The check only blocks a merge if you enforce the policy and make it a required check. If a GitHub branch rule requires one approval, Claude's approving review can be that approval.
- Built-in protected files are policy and classifier files, REVIEW.md, CODEOWNERS and a few Git files. The docs say not to rely on anything else being protected, and name .github, CLAUDE.md, AGENTS.md and .mcp.json as files to write rules for.
- Closing a review finding changes no code. If your rules let people resolve findings, a failed review can read pass with nothing fixed.

Anthropic says merged PRs on the Claude Code team more than doubled from June to September while the share of reverted PRs fell by more than 40%, with Claude's review as one layer of a broader process. That is one team with its own tests and reviewers, not a benchmark you can borrow.

My takeaways:
- Treat approvals.yml as privileged code: exclude authors from seats on risky paths with "!pr/authors", and protect the .claude and .github folders explicitly.
- Run observe mode first and compare its verdicts with what your reviewers actually did. Observe mode still bills for reviews.
- Write the strict verdict on the rule and the lighter one in an override, so a classifier with no answer leaves the strict one.

The real question is no longer "can the model review code?" It is "which paths may a rule approve, and who can change the rule?"

What is the first path in your repo you would let an agent approve?

#ClaudeCode #CodeReview #SoftwareEngineering #AIAgents #DevOps

Sources:
1. Introducing Claude Ship (Anthropic, Nov 23, 2026): https://claude.com/resources/articles/introducing-claude-ship
2. Claude Approvals (Claude Code Docs): https://code.claude.com/docs/en/approvals
3. Claude Approvals policy file reference (Claude Code Docs): https://code.claude.com/docs/en/approvals-policy
4. Anthropic launches Claude Ship (TechCrunch, Nov 23, 2026): https://techcrunch.com/2026/11/23/anthropic-launches-claude-ship-letting-ai-agents-review-fix-and-approve-code-changes
