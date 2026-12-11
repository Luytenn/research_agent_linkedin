# Review: 2026-12-10 Decision models as agent tool-call guards

## Fact-check (fact-checker agent definition, applied inline against cited sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Independent test on Latent Space Dec 10 by Katrina Rai | 1 | supported | Page shows "Dec 10" without year; dated 2026 by digest and retrieval date |
| Gemini Decision 1 / Jev 1.14 / Clef as allow-or-stop guards | 1 | supported | |
| Decision models return typed answers with probabilities, no text | 3, 4 | supported | |
| 1,019 calls, 578 legit, 441 hijacked; 99.7% all three with results shown | 1 | supported | |
| Hard tier 58 hijacks with legitimate twins; missed 13.8% / 20.7% / 43.1% | 1 | supported | |
| Hidden text legit blocked 6.1% / 0.7% / 1.2% | 1 | supported | |
| Repeat identical 100% / 33.6% / 100%; only Jev allowed hijacks at 95%+ | 1 | supported | |
| Latency 199-290 ms; cost $23 / $37 / $91 per M decisions | 1 | supported | cost is author's estimate, labelled "estimated" |
| Gaps within noise; rankings move 10-11 points with format | 1 | supported | |
| Code and data on GitHub | 2 | supported | repo exists, MIT |
| 0.14 band to second check | 1 | supported | |
| Codelab quote "Test your thresholds on the model you deploy." | 3 | supported | exact quote |
Dropped: digest claim that Clef matched Gemini's hard-tier miss rate (contradicted by table).

| Check | Result | Notes |
|-------|--------|-------|
| Factual accuracy | pass | All numbers trace to source 1; one contradictory secondary claim dropped. |
| Originality | pass | Own framing (headline accuracy vs failure modes) and own 5-step checklist. One short quote. |
| Writing | pass | Hook first line, short paragraphs, bullets, numbered list, question, 5 hashtags, 2878 chars. |
| Relevance | pass | AI agents, agent security. |
| Image quality | pass | 1920x1080 local Pillow render, opened and checked: two-line headline, one-line subtitle (shortened after first render wrapped), 4 chips, footer legible. |
| Sources | pass | 1 primary independent study + repo, 2 official vendor pages, 1 secondary outlet. |

Limitations: single-author test; Latent Space page shows no year; the hook's 99.7%/43% pair applies to Jev specifically (post body makes that clear).
