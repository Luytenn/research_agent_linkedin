# Review: 2026-12-12 Cloudflare security-audit-skill v2

## Fact-check (fact-checker agent definition, applied against primary sources)
| Claim | Source | Verdict |
|---|---|---|
| Model claimed it "successfully executed" an exploit that never ran; second model agreed | [1] | supported |
| Released Dec 9; v1 in June let the model run the whole audit; coverage varied invisibly | [1] | supported |
| Supports Claude Code, Codex, OpenCode, Pi | [2] | supported |
| Scripts plan/split/merge/report; models review and check; read-only per-unit reviewers; two passes | [1] | supported |
| Separate checker re-traces findings, may answer "unclear" | [1] | supported |
| "kind of a harness pretending to be a skill" | [1], [3] | supported |
| Blind test 10 bugs/10 repos: 7 found, critical part of 8th, 2 missed in third-party code, ~$190 | [1] | supported |
| Two runs agreed on nearly 90% of known bugs | [1] | supported |
| Full audit ~$15-100; incremental ~1/5 | [1]; README 16-20% tokens [2] | supported |
| Findings are leads, not proof; default audit runs no code | [2] | supported |
| ~Half of medium/low findings noise or overstated (authors' measurements) | [2] | supported |
| One run surfaces ~half of what repeated runs find together | [2] | supported |
Takeaway bullets and closing question are opinion, labeled as such ("What I take from it").

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | pass | All 12 factual claims supported by primary sources; numbers attributed as Cloudflare's own. |
| Originality | pass | Own framing (enforce in code vs. ask in prompt); no copied text beyond short attributed quotes. |
| Writing | pass | Hook first line, short paragraphs, 3 takeaways, question, 5 hashtags, 2,828 characters (< 3,000). |
| Relevance | pass | AI agents, Claude Code, engineering automation, AppSec. |
| Image quality | pass | 1920x1080 rendered locally (exit 0); headline wraps cleanly to two lines; subtitle, chips and footer fit. |
| Source validity | pass | Two primary (Cloudflare blog, GitHub README), two secondary. |

Caveat: performance figures are vendor-reported; no independent benchmark yet.

Facebook publish: attempted once, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried.
