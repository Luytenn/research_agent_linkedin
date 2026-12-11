# Review

Fact-check (fact-checker method, each claim checked against the cited source):

| Claim | Source | Verdict |
|---|---|---|
| Released Dec 8 by GitHub Security Lab, free CLI extension | 1 | supported |
| Install command and `--yes --dry-run` usage; dry run previews without applying | 1, 2 | supported |
| Admin access to a public repository | 1, 2 | supported |
| The five settings | 1, 2, 4 | supported |
| Changes settings only, never source code | 1 | supported |
| Warns before enabling legacy branch protection when rulesets exist | 1 | supported |
| "a starting point, not a full security program" | 1, 4 | supported (quote) |
| Code scanning doesn't block merges unless configured | 1 | supported |
| Push protection only stops supported secret types | 4 (README: 300+ types, 180+ providers) | supported |
| Dependabot PR needs review, test, merge, deploy | 1 | supported |
| Leaked key must be revoked/rotated; deleting from latest commit leaves it in history | 1, 4 | supported |
| Dependabot alerts turned off on most repos with no activity in past year, same day | 3 | supported |
| Archived not deleted; any push turns them back on | 3 | supported |
| Exceptions: enforced security configuration; enterprise policy blocking admin changes | 3 | supported |

Dropped/softened: first hook draft claimed "most public repos are missing at least one setting"; no source gives such a statistic, so the hook was rewritten. "quietly" removed (it was announced in the changelog). Ruleset wording changed from "asks" to "warns" to match the source. Image subtitle changed from "lose" to "pause" Dependabot alerts (alerts are archived, not deleted). Dependabot changelog title corrected to the page headline.

- Factual accuracy: pass
- Originality: pass (own framing: a one-shot baseline vs settings that drift on dormant repos; checklist)
- Writing: pass (hook first line, short paragraphs, under 3,000 characters, 5 hashtags)
- Relevance: pass (software engineering automation, supply chain security)
- Image quality: pass (1920x1080, headline and subtitle fit, checked visually; re-rendered once for accuracy)
- Sources: pass (3 primary GitHub, 1 reputable security news)

Facebook publish: failed, exit 1, Graph API OAuthException 190/463 (Page token expired 2026-12-08 16:00 PST). Not retried.
