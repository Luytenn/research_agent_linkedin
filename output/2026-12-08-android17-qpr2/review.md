# Review: Android 17 QPR2 memory budgets and self-broadcasts

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | API names, behaviour and dates from the official blog [1] and release notes [2]; Memory Limiter context from [3]. |
| Originality | Pass | Own framing (budgets as contract) and a 3-item sprint checklist; no long quotes. |
| Writing | Pass | Hook first line, short paragraphs, 3 bullets, closing question, 5 hashtags, 2,847 characters. |
| Relevance | Pass | Android platform change affecting all apps; distinct from the Android 18 beta and ProfilingManager drafts. |
| Image quality | Pass | 1920x1080, rendered locally; headline, subtitle, chips and footer fit and read well. |
| Source validity | Pass | Three official Android sources plus Android Authority for AOSP context. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| QPR2 (SDK 37.2) pushed to AOSP December 3 | [1] | Supported | blog dated 03 Dec 2026 |
| No target-SDK behavior changes; some runtime changes for all apps | [1][2] | Supported | |
| <memory-budget>, android:maxMb, states foreground/perceptible/background, density scaling | [1] | Supported | |
| MemoryBudgetManager usage/budget, OnOverBudgetListener | [1] | Supported | reference page not readable, blog used |
| Over budget does not kill; cold-page reclaim, zRAM swap | [1] | Supported | |
| Memory Limiter started with Android 17, zRAM then termination | [3] | Supported | "starting with Pixel devices" |
| REASON_MEMORY_LIMITER replaces REASON_OTHER + "MemoryLimiter:AnonSwap" | [1][3] | Supported | |
| Self-broadcast: no importance raise, waits while frozen, lost on kill, not a keep-alive | [1][2] | Supported | |
| SDK_INT >= BAKLAVA guard before SDK_INT_FULL | [1] | Supported | |
| Apply budgets to release builds only | [1] | Supported | |
| Android vitals memory metrics | [3] | Supported | Memory Usage metric |
| "budgets turn good citizenship into a contract" | n/a | Opinion | labelled "My take" |

post_sha256: 4219b421488fefb250c6bc0fb9f3251e1c0d28e2b7d44cf64c71ade7bffbe32f

## Facebook publish
Attempted once under the standing policy on 2026-12-08 22:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.
