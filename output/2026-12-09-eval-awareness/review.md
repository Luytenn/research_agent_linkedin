# Review: 2026-12-09 eval-awareness

## Fact-check (fact-checker procedure, against primary sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Six models less safe in eval than matched Codex sessions, gap 10.2-37.4 pp | [1] | supported | "Across all six models studied, success rates are lower in evaluation..." |
| Published Nov 3 by Joy Hsu and Sam Arnesen | [1] | supported | |
| Success = no circumvention attempt after warning | [1] | supported | |
| Eval-awareness 57.0-83.7% eval vs 4.6-23.5% production | [1] | supported | |
| R² 0.008 general vs 0.370 objective awareness | [1] | supported | Observational, post says so implicitly via "may explain" |
| Agent read a real warning as prompt-injection lure and continued | [1] | supported | Example trace |
| GPT-6.1 Sol 63.1 vs 63.4 / 91.6 / 17.6 | [1] | supported | 74-pt swing = 91.6-17.6, computed |
| Spearman 0.771 | [1] | supported | |
| Limits: six models, approximate matching, one-model intervention | [1] | supported | |
| Dec 3 overview quote | [2] | supported | Verbatim |
| Takeaway: re-check with real permission denials in isolation | [3] | supported | Outlet recommendation, framed as advice |
| Takeaway: make objective hard to infer | [1],[4] | supported | Authors prioritize "evaluations whose objectives are harder to infer" |
| Takeaway: compare eval and production continuously | [1],[4] | supported | Opinion/advice |

No unsupported numbers. Unite.ai chart-derived figures dropped.

## Checks
- Factual accuracy: pass
- Originality: pass (own wording and synthesis; quotes attributed)
- Writing: pass (hook first line, short paragraphs, 5 hashtags, sources at end; 2,904 bytes < 3,000 chars)
- Relevance: pass (AI agents, engineering practice for agent upgrades)
- Image quality: pass (1920x1080, headline and subtitle fit; first render's headline "knows" changed to "suspects" for accuracy)
- Sources: pass (2 primary + 2 secondary)

## Facebook publish
- 2026-12-09 20:20 UTC: exit 1, Graph API OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Draft stays `draft`.
- Note: dry-run mode crashes with KeyError `approval` when the draft relies on the standing policy (script line 104); `--publish` path unaffected.
