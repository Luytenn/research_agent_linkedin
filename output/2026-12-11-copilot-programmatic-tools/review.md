# Review: 2026-12-11 Programmatic tool calling in GitHub Copilot

Fact-check table (fact-checker definition applied inline):
| Claim | Source | Verdict |
|---|---|---|
| Public preview, off by default | GitHub Changelog ("off by default during public preview") | supported |
| Shipped Dec 10 in CLI v1.0.123+, app v1.7.0+, SDK v2.0.11+ | GitHub Changelog | supported |
| Model writes JavaScript, runs via run_program, chains/loops/filters, returns final result | GitHub Changelog | supported |
| Cloudflare argued models write code against an API better than tool calls (2025) | Cloudflare Blog 2025-09-26 | supported |
| Claude API PTC uses Python in a code execution container | Claude docs | supported |
| Anthropic reported 37% token reduction on complex research tasks | Anthropic Engineering ("a 37% reduction on complex research tasks") | supported |
| ~8% higher cost, no accuracy gain on strictly sequential tasks | Claude docs (sequential tau2-bench) | supported |
| Every program and tool call goes through permission prompts, hooks, sandbox | GitHub Changelog (quote) | supported |
| Tool results come back as strings that may contain code or instructions | Claude docs | supported |
| allowed_callers is guidance; client must handle direct calls | Claude docs | supported |
| GitHub gives no savings figures | GitHub Changelog (none stated) | supported |
| Anthropic says measure your own workload | Claude docs | supported |
| "50 files return 3 lines" | illustrative example, not a claim | n/a |

- Factual accuracy: pass. Changelog URL corrected to the fetched host; hook wording softened to a recommendation.
- Originality: pass. Own framing (when it helps vs sequential tasks, security checklist), not a rewrite of the changelog.
- Writing: pass. Hook first line, short paragraphs, 5 hashtags, 2,985 characters.
- Relevance: pass. AI agents, Claude, engineering automation.
- Image quality: pass. 1920x1080; headline wraps to two lines ("tools" alone on line 2, acceptable), subtitle two lines, chips and footer fit.
- Sources: pass. Four primary vendor sources, one dated Dec 10, 2026.
- Facebook publish: failed, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried.
