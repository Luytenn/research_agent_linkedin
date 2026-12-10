# Review: 2026-12-10 Proton Lumo Code privacy features

## Fact-check (fact-checker agent definition applied inline, 14 claims)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Released Dec 10, open source, macOS/Windows/Linux, OpenAI-compatible Lumo API | 1, 3 | supported | |
| Requests encrypted on device before Swiss/EU inference servers | 1, 4 | supported | |
| Inference server holds private key and decrypts prompt | 2 | supported | Post says "write-up for Lumo" (post is about Lumo generally) |
| No-logs is a promise you trust | 1, 2, 4 | supported (opinion framing) | |
| Privacy mode placeholders: emails, phones, cards, API keys, custom terms; restored in reply | 1 | supported | |
| Optional on-device model for names and places | 1 | supported | |
| Third-party providers' policies apply | 1 | supported | |
| Project-folder read/write boundary | 1 | supported | quoted |
| Plan mode read-only; rules can block pushing | 1 | supported | |
| Signed session log; lumo verify checks record and files | 1 | supported | |
| Hunting: trackers, CI, tickets; separate checkout, tests, draft GitLab MR; never merges | 1 | supported | |
| No coding benchmarks; licence not named | 1, 3, 4 | supported | |
| Outside coverage: trust depends on independent review | 4 | supported | |
| "Agent audit trails are usually plain logs" | none | opinion | phrased as author's view |
No numbers in the post. Leaked memo / ZDNET skepticism dropped (unverified).

| Check | Result | Notes |
|-------|--------|-------|
| Factual accuracy | pass | All factual claims supported by primary Proton pages. |
| Originality | pass | Own framing: "where each privacy promise stops"; no long quotes. |
| Writing | pass | Hook first line, numbered features, caveats, takeaways, question, 5 hashtags. 2,884 characters. |
| Relevance | pass | AI coding agents, privacy, engineering practice. |
| Image quality | pass | 1920x1080 local Pillow render, opened and checked; subtitle shortened after first render wrapped one word. |
| Sources | pass | 2 primary (Proton) + 2 secondary. |

Limitations: licence and repository URL not found; security model read from a Chinese-language copy of Proton's post.
