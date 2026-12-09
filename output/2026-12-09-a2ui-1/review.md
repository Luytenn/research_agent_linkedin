# Review: Google A2UI 1.0

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | All protocol details from the official evolution guide [2] and spec [3]; status, renderers and adopters from the Google blog [1]; cross-checked with InfoQ [4]. |
| Originality | Pass | Own framing (permission model as the key feature) and Android takeaway; short quoted phrase "coming soon" only. |
| Writing | Pass | Hook first line, short paragraphs, bullet list, closing question, 5 hashtags, 2,532 characters. |
| Relevance | Pass | AI agents plus Android/Compose angle; not covered in the last 30 days. |
| Image quality | Pass | 1920x1080 rendered locally; headline shortened twice to avoid an orphan word; text fits (checked visually). Script showed 4 of 5 chips by width. |
| Source validity | Pass | Three official sources (Google blog, a2ui.org spec and guide) plus InfoQ. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| A2UI 1.0 is the first stable release of Google's open generative UI protocol | [1] | Supported | spec page labels v1.0 "Current" |
| Agent sends declarative JSON from a trusted catalog, not code; native widgets render it | [1][3] | Supported | |
| 0.9 was one-way; 1.0 adds callRendererFunction and callAgentFunction | [2][4] | Supported | |
| Reservation picker can check availability | [1] | Supported | paraphrase of blog example |
| allowedCallers values and rendererOnly default; INVALID_FUNCTION_CALL | [2][3] | Supported | |
| requiresUserActivation, openUrl only from user action | [2][3] | Supported | |
| Five breaking changes listed | [2] | Supported | |
| Renderers React/Angular/Lit/Flutter/SwiftUI; Compose v0.9.1, 1.0 "coming soon" | [1][4] | Supported | blog lists renderers but not per-renderer versions except Compose |
| Atlassian (Jira), Alation, ByteDance Lynx renderer | [1][4] | Supported | |
| Keep A2UI parsing behind a data-layer interface | n/a | Opinion | labelled as advice |
| Python SDK lacks v1.0 helpers (InfoQ) | [5] | Contradicted | issue closed 2026-11-06; dropped |

post_sha256: 11d829c115b7fb482e0c4c23aefe5f904f2f13800706616c3ace9ed1573a3587

## Facebook publish
Attempted once under the standing policy on 2026-12-09 01:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.
