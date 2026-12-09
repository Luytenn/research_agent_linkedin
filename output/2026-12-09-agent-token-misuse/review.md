# Review: Google Agent Anomaly Detection, Token Misuse detector

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | Every product claim traced to the Google blog [1] or docs [2]; numbers quoted exactly as in [1]. |
| Originality | Pass | Own framing (cost as a security signal, enforcement hook); one short phrase paraphrased, no copied paragraphs. |
| Writing | Pass | Hook first line, short paragraphs, two bullet lists, closing question, 5 hashtags, 2950 characters. |
| Relevance | Pass | AI agents / engineering automation; not covered in the last 30 days. |
| Image quality | Pass | 1920x1080 rendered locally. First render (title "When agents burn tokens") wrapped with orphan words in title and subtitle; re-rendered with shorter text, checked visually, all text fits. Script showed 4 of 5 chips by width. |
| Source validity | Pass | Three official Google sources plus Help Net Security. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Token Misuse detector added Dec 3 to Agent Anomaly Detection | [1] | Supported | blog dated 2026-12-03 |
| Private Preview, on by default, ADK 2.1.0+ | [1][2] | Supported | [3] said ADK 1.2+ in September; newer sources win |
| Nothing errors out, looks like normal traffic | [1] | Supported | paraphrased |
| Three patterns incl. 30,000-word example | [1] | Supported | |
| Two-stage: statistical pass, Gemini reads flagged sessions | [1][3] | Supported | |
| ~2 minutes behind, no latency, never blocks | [1] | Supported | |
| Findings in Security Command Center with severity, probability, explanation, fixes | [1][2] | Supported | |
| 7-hour A/B test, recall 29%->76%, precision 94%->98%, zero FP on power users | [1] | Supported | simulated traffic, stated in post |
| Tuned on document review | [1] | Supported | |
| Cap single-turn output / follow-ups without new source | [1] | Supported | presented as takeaway, aligned with source |
| ADK callback reads findings via API and stops session | [1][3] | Supported | |
| Cost is a security signal; flat caps punish best users | n/a | Opinion | labelled as takeaways |

post_sha256: ad221dfa61ca81b6bb75ed57df2fa1f931c9a0008e8d40a9d7a126a3d204738a

## Facebook publish
Attempted once under the standing policy on 2026-12-09 03:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.
