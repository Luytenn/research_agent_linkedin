# Review: Porter + ProfilingManager

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | Every number from the Porter case study [1]; API levels and behaviour from official docs [2][3][4]. |
| Originality | Pass | Own framing: three root causes as a checklist, plus a take on minSdk. No long quotes. |
| Writing | Pass | Hook first line, short paragraphs, 3 bullets, closing question, 5 hashtags, 2,953 characters. |
| Relevance | Pass | Android performance engineering; distinct from previous Android 18 / Compose / Kotlin drafts. |
| Image quality | Pass | 1920x1080, rendered locally; headline, subtitle, chips and footer fit and read well. |
| Source validity | Pass | Official Android Developers blog and documentation only. Metrics are Porter's own, stated in the post. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| 25 Activity instances alive from uncancelled location request | [1] | Supported | "25 instances of MainActivity" |
| Published December 7 | [1] | Supported | 07 Dec 2026 |
| Indian goods transport platform, over a million driver-partners a month | [1] | Supported | |
| ANRs -56%, OOM/week -71.5%, P99 memory -35.5%, late June to early Sept, Android vitals | [1] | Supported | results table |
| Porter's own measurements | [1] | Supported | disclaimer |
| CancellationTokenSource + invokeOnCancellation fix | [1] | Supported | |
| REPLACE, zero delay, 625,000+ objects, ~65% of heap | [1] | Supported | |
| 4.5 MB GIF, median ~80% janky frames, ~850 ms stall | [1] | Supported | single stall, worded as such |
| App-driven profiling API 35, four profile types, AndroidX Core builders | [2][4] | Supported | |
| Triggers Android 16, ANR / app fully drawn, background trace snapshot when running | [3] | Supported | |
| Rate limited; triggers persist across restarts | [3] | Supported | |
| ANR triggers insufficient due to CPU starvation; heap monitor + UI-journey traces | [1] | Supported | |
| Gzipped uploads on unmetered Wi-Fi | [1] | Supported | |
| "a low minSdk is no excuse..." | n/a | Opinion | labelled "My take" |

post_sha256: 69afbe45b8dbfe014f2f139f3e631c55084b1a85cc7936953b85ab5689fc22b1

## Facebook publish
Attempted once under the standing policy on 2026-12-08 21:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.

Note: the dry run (`--draft` without `--publish`) crashes with KeyError 'approval' when the draft relies on
the standing policy, because the dry-run output reads meta["approval"]["approved_by"]. Publishing path is unaffected.
