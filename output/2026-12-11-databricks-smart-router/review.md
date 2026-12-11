# Review

Fact-check (fact-checker method, each claim checked against the cited source):

| Claim | Source | Verdict |
|---|---|---|
| 82% of internal sessions on a frontier model; 12% need the most capable one | 1 | supported (quote) |
| Made available Dec 9 via Unity Gateway | 1 | supported (release stage not stated anywhere, so not claimed) |
| Works with Claude Code and Codex CLI; lead model plans, cheaper models take simpler tasks | 1, 2 | supported |
| Two-week randomized crossover, nearly 800 engineers, week on/week off | 1 | supported |
| Longest sessions nearly half the cost, typical sessions more than a third less | 1 | supported |
| Opt-outs under 2% of sessions | 1 | supported |
| 17 models: 72.6% -> 87.6% success, $3.61 -> $0.35 per task vs best single model | 1, 4 | supported |
| Most routers promise 50-80% savings teams often don't see | 1 | supported (paraphrase) |
| EXECUTE access to every candidate model required | 2, 3 | supported |
| Ignores fallback destinations incl. budget-based | 3 | supported |
| Without `ug` no routing; GitHub Copilot unsupported | 3 | supported |
| Savings are estimates vs Opus 5.5 / GPT-6.1 Sol baseline; report only for completed work | 2, 3 | supported |

Dropped/softened: hook first said "82% of coding-agent sessions" without attribution; rewritten as Databricks' internal sessions. "Opened to customers" changed to "made available" (no GA/preview status in sources). "Never see" softened to "often don't see" to match the blog. X post claim (66% fewer failures) not used. All performance numbers are labelled as Databricks-reported.

- Factual accuracy: pass
- Originality: pass (own angle: judge routers with a crossover test, check the frontier-vs-need gap in your own logs, config pitfalls from docs)
- Writing: pass (hook first line, short paragraphs, 2,759 characters, 5 hashtags, question, references)
- Relevance: pass (AI agents, Claude Code, engineering automation cost)
- Image quality: pass (1920x1080, checked visually; re-rendered once to fix an orphaned word and match the 12% wording)
- Sources: pass (3 primary vendor/docs, 1 secondary news; evidence is vendor-reported and said so)

Facebook publish: failed, exit 1, Graph API OAuthException 190/463 (Page token expired 2026-12-08 16:00 PST). Not retried.
