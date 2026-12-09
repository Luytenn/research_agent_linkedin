# Review: Google Play adaptive quality requirements (April 2027)

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | Dates, tiers and enforcement from the official Play post [1]; Tier 3 test IDs from [2]; games from [3]; cross-checked with [4]. |
| Originality | Pass | Own framing (Tier 3 = enforced basics) and 3-step sprint plan; one short official quote. |
| Writing | Pass | Hook first line, short paragraphs, bullets, closing question, 5 hashtags, 2,906 characters. |
| Relevance | Pass | Publishing gate for every Android app; distinct from earlier Android 18 / QPR2 / ProfilingManager drafts. |
| Image quality | Pass | 1920x1080 rendered locally; headline, subtitle, chips and footer fit and read well (checked visually). |
| Source validity | Pass | Three official Android sources plus 9to5Google. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Announced November 18 | [1] | Supported | blog dated 18 Nov 2026 |
| April 2027: Tier 3 baseline + foldable screenshots for new apps and updates | [1][4] | Supported | |
| Quote on no publish/update and reduced visibility | [1] | Supported | verbatim |
| Existing un-updated apps remain downloadable | [1] | Supported | |
| No letterboxing/compat mode; state kept for scroll, text, playback; multi-window | [1][2] | Supported | |
| Keep updating when unfocused, release camera/mic | [2] | Supported | Multi-Resume, T-Multi-Window_Resources |
| Camera preview, external keyboard, mouse/trackpad, stylus in Tier 3 | [2] | Supported | |
| August 2027 target API 37 removes orientation/resizability opt-outs on large screens | [1][4] | Supported | |
| Games: foldable screenshots April 2027, Tier 3 August 2027 | [3][4] | Supported | |
| T-Config_State / T-Config_Combinations; 1:1 and 4:3 foldable emulators | [2] | Supported | |
| 3 foldable screenshots; Play Console already accepts them | [1] | Supported | live since Nov 2026 |
| screenOrientation / resizeableActivity locks are what gets punished | [1][2] | Opinion | labelled "My take", grounded in [2] test notes |

post_sha256: 5e2831124e5196a798b8a9eb989818111e9b39dfef73e694653353bce8725e49

## Facebook publish
Attempted once under the standing policy on 2026-12-08 23:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.
