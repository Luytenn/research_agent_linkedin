# Research: PyTorch GreenLight, scoping an AI reviewer's approval authority (2026-12-12)

## Why this topic
Not covered in the last 30 days (no GreenLight, RADAR or AI-approval-of-PRs entry in memory/topics.md). Closest past topics are REVIEW.md for Claude Code reviews (2026-12-09) and coding-agent patch quality; neither covers an AI reviewer holding merge approval authority.

## Facts (sourced)
- GreenLight is an open-source PyTorch AI reviewer; InfoQ (Nov 27, 2026) calls it an open-source take on Meta's RADAR, which lands low-risk code changes without waiting on a human, and says it lets a PyTorch AI reviewer approve PRs from its own maintainers. [InfoQ]
- Scan every five minutes; LAND approves and labels; NO_LAND withdraws any earlier GreenLight approval. [InfoQ]
- PR #9417 (merged Nov 12, 2026): eligibility widens to every approver merge_rules.yaml names, on any path; hard stops (security, CI privilege/merge gating, merge authorization, pinned third-party code, re-landing reverts, public API changes, hiding CI failure) go to NO_LAND; "when you cannot settle whether a step applies, NO_LAND"; >200 files gets scope_too_large NO_LAND. [PR #9417]
- PR #9643 (merged Nov 30, 2026): partially reverts #9417. The "Greenlight Review Bot" rule (patterns *) lets greenlight's approval alone merge any file, so an approver trusted with one directory could get a LAND anywhere. Now authority only when a single valid merge rule names the author and covers every changed file; rules checked one at a time; otherwise verdict recorded in shadow. Fails closed on >200 entries, empty listing, filename count mismatch vs changed_files; "head or base moved" check. [PR #9643]
- RADAR (arXiv 2605.30208, Meta, PACMSE/ASE): reviewed 535K+ (535,290) diffs, landed 331K+ (331,720); ~1/3 revert rate and ~1/50 production-incident rate of non-RADAR diffs; ACR confidence >=8/10; risk caps P50 allowlisted runbooks, P20 other bots, P5 human diffs; runbooks need 60-day zero-PI record, up to 2,000 diffs/day; open-source, SOX-scoped and extra-review code excluded. Threat to validity §6.3: "Because diffs are not randomly assigned to RADAR, unobserved confounding can influence observed changes." [arXiv]

## Opinions / framing (mine)
- The AI's authority should never exceed the author's own per-file ownership.
- Code review is turning into a permissions problem.

## Contradictions / caveats
- InfoQ describes file-specific approval rights; #9417 (Nov 12-30) allowed any path. Both are right for different dates; #9643 restored path scoping (NeoTeo noted the conflict without resolving it).
- InfoQ URL slug ("uber-agent-spend-steady") does not match its title but resolves to the article.
- GreenLight README (github.com/pytorch/test-infra/tree/main/greenlight) could not be fetched (robots); head-SHA merge-gate details from NeoTeo were not used in the post.
- RADAR revert/PI ratios are observational, not causal.
