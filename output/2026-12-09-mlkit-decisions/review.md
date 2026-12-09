# Review: ML Kit GenAI Decisions API (alpha)

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | All numbers from the official blog [1] and docs [2], cross-checked with [3]. |
| Originality | Pass | Own framing (classification vs generation), planning checklist and architecture take; one short quote. |
| Writing | Pass | Hook first line, short paragraphs, bullets, closing question, 5 hashtags, 2,909 characters. |
| Relevance | Pass | New Android on-device AI API from 2026-12-08; distinct from earlier drafts. |
| Image quality | Pass | 1920x1080 rendered locally; headline wraps to two lines, subtitle, chips and footer fit and read well (checked visually). |
| Source validity | Pass | Three official Google sources plus the cloud API announcement for context. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Released December 8 in alpha, artifact 1.0.0-alpha1 | [1][2] | Supported | |
| Gemini Nano 4 through Android AICore | [1][2] | Supported | |
| BooleanQuestion / ChoiceQuestion 2-26 / ScoreQuestion 2-10 | [2] | Supported | |
| Probabilities 0.0-1.0 plus confidence | [1] | Supported | |
| Single pass, 3.8x to 5.5x speedup | [1][3] | Supported | |
| Roughly half the energy | [1][3] | Supported | [1] 50% reduction, [3] over 50% |
| "under several hundred ms on most devices" | [1][3] | Supported | verbatim, warm single-question text |
| No weights in APK; model downloaded on first use | [1][2][3] | Supported | |
| Use cases: gate cloud spend, camera input, intent routing | [1] | Supported | |
| Alpha, no SLA, no deprecation policy | [2] | Supported | |
| Foreground only, AICore blocks background | [1][2] | Supported | "no WorkManager jobs" is an inference |
| checkStatus() UNAVAILABLE on unsupported devices; fallback | [1][2] | Supported | |
| Do nothing when confidence below 0.3 (example) | [2] | Supported | |
| Hilt-injected domain interface | n/a | Opinion | labelled "My take" |

post_sha256: c8a89cab40142b53742651da4e5acba8956ee45ff4fde77b2256d6b5b35af8d2

## Facebook publish
Attempted once under the standing policy on 2026-12-09 00:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.
