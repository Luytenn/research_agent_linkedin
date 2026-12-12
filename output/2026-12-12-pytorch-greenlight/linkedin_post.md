An AI reviewer's approval should never reach further than the human author's own rights. PyTorch learned that in 18 days.

PyTorch's GreenLight is an open-source AI reviewer that can approve pull requests from PyTorch's own maintainers. InfoQ describes it as PyTorch's take on Meta's RADAR, the internal system that lands low-risk diffs without a human reviewer. A scan runs every five minutes. A LAND verdict approves and labels the PR; a NO_LAND verdict withdraws any earlier approval.

The interesting part is the scope rule. On Nov 12, PR #9417 made any author named in any merge rule eligible, on any path. The follow-up, PR #9643 (merged Nov 30), explains the problem: a catch-all rule lets GreenLight's approval alone merge any file, so an approver trusted with one directory could get a LAND on changes anywhere. The fix: a verdict carries authority only when one merge rule names the author and covers every changed file. Everything else is still reviewed, but in shadow mode.

It also fails closed. Over 200 files, an empty listing, a file count that does not match the PR, or a head or base that moved during review: no authority. Hard stops such as security, CI privileges, merge authorization, public API changes and hiding CI failures go to NO_LAND, and "when you cannot settle whether a step applies, NO_LAND."

Meta's RADAR paper shows why teams want this. RADAR has reviewed 535K+ diffs and landed 331K+. Its diffs saw about a third of the revert rate and about 1/50 of the production-incident rate of other diffs. The authors are careful: diffs are not randomly assigned to RADAR, so unobserved confounding can influence the comparison.

What I would copy before letting an AI approve anything:
- Scope the AI's authority to the author's existing ownership, per file, not per person.
- Bind the verdict to the exact head and base it reviewed.
- Make "unsure" mean "no", and keep a shadow mode to measure before you grant authority.

Code review is becoming a permissions problem. Who in your org decides what an AI reviewer is allowed to approve?

#CodeReview #AIAgents #SoftwareEngineering #DevOps #PyTorch

Sources:
1. GreenLight: grant authority only when one merge rule naming the author covers every changed file (pytorch/test-infra PR #9643): https://github.com/pytorch/test-infra/pull/9643
2. GreenLight: linear review policy with broad rules, eligibility for any merge-rule approver (PR #9417): https://github.com/pytorch/test-infra/pull/9417
3. Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency (arXiv 2605.30208): https://arxiv.org/abs/2605.30208
4. Meta Brings Code Review Auto-Approval More Mainstream with PyTorch GreenLight (InfoQ, Nov 27, 2026): https://www.infoq.com/news/2026/11/uber-agent-spend-steady/
