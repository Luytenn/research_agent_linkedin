# Review: 2026-12-13 Claude Approvals policy file defaults

## Fact-check (fact-checker agent)
24 claims checked against Anthropic [1], Approvals docs [2], policy reference [3], TechCrunch [4]. None contradicted or unsupported; every number sourced.
| Claim | Verdict | Action |
|---|---|---|
| Nov 23 launch, Team/Enterprise, GitHub | supported | |
| Code Review GA, Steward/Approvals beta | supported | |
| PR Steward "fixes" CI/conflicts/feedback | partially | changed to "steps in on" |
| Approvals reads .claude/approvals.yml | supported | |
| Starter: two people or one when review passes; author fills a seat | supported | |
| "author plus Claude's approval meet the rule" | partially | rewritten: author's own seat meets the rule, Claude posts the approval, .claude/ still needs two |
| Condition can't read CI | supported (verbatim) | |
| Blocks only if enforced + required; Claude's review can satisfy a 1-approval branch rule | supported (verbatim) | |
| Protected files list; docs name .github, CLAUDE.md, AGENTS.md, .mcp.json | supported | |
| Closing a finding changes no code | supported (verbatim) | |
| Merged PRs >2x Jun-Sep, reverts share -40%+, one layer | supported (Anthropic only) | attributed to Anthropic |
| Observe mode bills | supported | |
| Strict verdict on rule, lighter in override | supported | wording tightened |
| "!pr/authors" | supported | |

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: the policy file is privileged code; defaults over model)
- Writing: pass (hook first, short paragraphs, 3 takeaways, question, 5 hashtags, 2,976 characters)
- Relevance: pass (Claude, engineering automation)
- Image quality: pass (1920x1080, headline 2 lines, subtitle 2 lines, 4 chips, footer readable)
- Sources: pass (2 official docs pages, official launch post, TechCrunch)
