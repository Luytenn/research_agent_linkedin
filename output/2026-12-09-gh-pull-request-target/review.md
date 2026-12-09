# Review: 2026-12-09 GitHub Actions pull_request_target default block

## Fact-check (fact-checker agent procedure)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Blocked by default since Dec 2 in public repos | [1][2] | supported | |
| Runs in base repo context, can read secrets; fork code can steal secrets/compromise pipeline | [1][2][3] | supported | |
| Socket links variants to Nx, PostHog, TanStack incidents | [5] | supported | attributed to Socket |
| Free, Team, Enterprise Cloud; private/internal unaffected; existing policy still applies | [1][2] | supported | |
| Evaluate mode first; brownouts Nov 9 and 16 | [2][3] | supported | |
| pull_request: read-only token, secrets withheld from forks | [3] | supported | |
| Treat workflow_run artifacts as untrusted; split untrusted code from secret access | [3] | supported | |
| Policy insights shows blocked runs; policy scoped to workflow files | [1][2][4] | supported | |
| Many AI reviewers need an API key on fork PRs | [3] + general | partially | framed as reasoning, no number given |
| "Pwn requests known for years" | [5] | supported | Socket: since at least 2021 |
No numbers without a source. No contradicted claims used.

## Checks
- Accuracy: pass
- Originality: pass (own wording, own action list)
- Writing: pass (hook first line, short paragraphs, 2,839 characters incl. sources, 5 hashtags)
- Relevance: pass (engineering automation, CI security, AI review bots)
- Image: pass. 1920x1080, headline and subtitle fit; four of five hashtag chips shown (renderer drops what doesn't fit), footer readable.
- Sources: pass (2 official changelog posts, 2 official docs pages, 1 reputable security vendor)

Result: ready as draft.
