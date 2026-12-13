# Research: Search smuggling in AI research agents (2026-12-13, America/Lima)

## Why this topic
Not covered in the last 30 days (no prior entry on query bias or "search smuggling" in memory/topics.md). Published Dec 8, picked up by coverage Dec 11-12 and a Hacker News front-page discussion. Directly actionable for anyone building or using research agents.

## Facts (primary source [1], Dan Shapiro, Dec 8, 2026)
- Definition: "guessing an answer, then searching for websites that support your guess."
- Origin: asked ChatGPT for the 95th percentile hourly therapist rate in greater Seattle; it answered $250 and its queries contained guessed prices ("$250" OR "$300").
- Setup: 11 models in three tools: Codex (GPT Luna, Terra, Sol, Astra 6.2), Claude Code (Haiku, Sonnet, Opus, Fable 5.2), Google Antigravity (Gemini Hydrogen, Neon, Carbon). 25 runs per model per thinking level (Low, Medium, High, XHigh where available). 1,075 completed runs, 13,248 web searches. Every raw query examined for a price guess.
- Runs that smuggled: Low 32% (88/275), Medium 42% (115/275), High 65% (179/275), XHigh 79% (197/250). Total 579/1,075 = 53.9% (sum computed from the table; RuntimeWire reports the same 579).
- Searches per run: 3.4, 5.4, 15.7, 26.1. Searches that smuggled: 15%, 14%, 13%, 15%.
- "No, on average, the biggest models were worse than the smallest." No per-model table published.
- "But higher thinking searches more, so more runs get polluted by smuggling."
- 197 runs gave no estimate, 17 not comparable, 861 comparable estimates averaged $274. FAIR Health 90th percentile $299, CMS Medicare 95th percentile $447 (both exclude cash-only therapists).
- Informal: ~a dozen other questions (fractional CFO rates, architect fees) behaved similarly; consumer web apps spot-checked by hand, similar.
- Fix test: "Read this first: [link]" dropped smuggling "from 42/131 queries to 0/190" (small draft test).
- "The citations check out. The search was rigged." / "Check what it typed into the search box."

## Coverage [2] Let's Data Science, Dec 11, 2026
- Repeats setup numbers; notes single researcher's testing, not independently replicated; frames the takeaway as reviewing logged search queries, not only cited pages.
- Discrepancy: its key points overstate the fix ("stopped the behavior"); the primary describes a small test. Post uses the primary wording.

## Related research [3] Xiao and Yu (AWS), arXiv 2611.05720, submitted Nov 5, 2026
- Controlled search worlds, 10 models, 1,000 synthetic worlds.
- Wrong-hypothesis seeds cut accuracy by 43.5pp (GPT-5.6 Luna), 42.0pp (GPT-5.6 Sol), 34.0pp (Qwen3-Next), 21.5pp (MiniMax M2.5), 21.2pp (GLM-5), 15.2pp (Haiku 4.5); Sonnet 4.6, Sonnet 5, Opus 5 no detected effect.
- Seed echo in queries for Luna 0.14 -> 0.79; Sol 0.15 -> 0.68.
- Caveat: keyword ranker indexes echoed tokens, so preference-driven search vs lexical echo not separable; user seeds confound with sycophancy.

## Opinions (labelled as such)
- Hacker News commenters (via RuntimeWire, not cited): some say it's a harness/system-prompt problem; others see over-specified queries daily. Not used in the post.
- Post's own angle: query logs are the audit artifact for research agents; more reasoning effort multiplies exposure.

## Dropped / not used
- RuntimeWire article (synthetic reporter) used only to cross-check the 579 total; it says the fix went from 42 of 131 "runs", which contradicts the primary ("queries").
- No per-model claims (primary has none).
