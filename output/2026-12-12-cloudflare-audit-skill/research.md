# Research: Cloudflare security-audit-skill v2 (2026-12-12, America/Lima)

## Topic selection
Not covered in the last 30 days (memory/topics.md has no entry on Cloudflare's security-audit skill; related past posts on harness cost and agent guards are different angles). Released Dec 9, 2026, within the news window.

## Facts (with source)
- Cloudflare Blog, Dec 9, 2026 (Dan Jones), "Open-sourcing the new security-audit skill": v1 (June) let the model run the whole audit; coverage varied invisibly between runs; a model claimed it "successfully executed" an exploit when nothing ran and a second model agreed. Conclusion: prompts can ask for behavior but not enforce it, so the workflow moved into code. [1]
- Scripts plan, split, merge, report; models only review and check. Small units, each with a read-only reviewer seeing only matching bug classes; two passes (code that exists, checks that should exist); cross-unit pass; separate checker re-verifies each finding against source and can return "unclear". Chains reported as one finding. [1]
- "kind of a harness pretending to be a skill." [1]
- Knowledge: thousands of internal vulnerability/incident records; catalogue of nearly 500 attack classes from ~2 years of disclosures; 451-case benchmark from 90 advisories across 90 OSS projects; ~10 "lenses" dropped (no measurable difference). [1]
- Blind test: 10 previously fixed bugs in 10 internal repos, pre-fix code, not tuned on; one run found 7, critical part of an 8th, missed 2 in third-party library code it didn't read; ~$190 total (~$19/repo). [1]
- Consistency: two runs agreed on nearly 90% of known bugs found; next most consistent OSS tool tested ~50% (unnamed). [1]
- Cost: full audit of a typical service ~$15-100 model spend; incremental ~1/5. [1] README: measured full audits $17-51, 1-2.5 h at medium effort; incremental ~13% of units, 16-20% of tokens. [2]
- Supported harnesses: OpenCode, Claude Code, Codex, Pi/oh-my-pi; Node.js 18+, git; tool use and sub-agents required. MIT license. [2]
- README limitations: findings are leads from reading source, not proof; default audit runs no code; a single run finds about half of what repeated runs find together; most high findings real, about half of medium/low noise or overstated; six-phase audit costs several times more and found fewer known defects without execution. [2]
- Earlier version passed 80,000 GitHub stars (secondary). [3]
- Independent use: Flavio Copes ran advise.cjs on a 3,061-file repo: 282 units, 391 agent processes, ~7 h at medium; scan-deps requires --yes before network calls. [4]

## Opinions / interpretation
- "Put must-happen steps in code, leave judgment to the model" is my takeaway, not Cloudflare's wording.
- All performance numbers are vendor-reported (Cloudflare); no independent benchmark.

## Note on two consistency numbers
Blog "~90% agreement" is on known bugs found across two runs; README "one run finds about half of what repeated runs find together" is about all findings. Different measures; both reported in the post with that distinction.
