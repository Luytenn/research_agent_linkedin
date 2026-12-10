# Research: Claude Usage Policy now bans cryptanalysis research (2026-12-10)

## Why this topic
Related to 2026-12-09 "AI-discovered crypto weaknesses and the P-256 CA distrust" (memory/topics.md), but this is a significant new development: a Usage Policy change and new model safeguards announced 2026-12-08, after that post's research. Focus here is what the policy blocks vs allows for engineers, not the browser deadlines. Other candidates checked: Android Developers Blog posts Dec 2-9 (Views to Compose, Porter, QPR2, Vulkan already covered; large-project build guidance and ML Kit Decisions were considered, not chosen); Claude Code December releases (REVIEW.md, guardrails already covered).

## Facts (primary sources)
- Claude changelog, 2026-12-08 "Updates to our Usage Policy and cyber safeguards for cryptanalysis":
  - From Dec 8 the Usage Policy prohibits using Claude to develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on.
  - Safeguards live on Claude Opus 5.5, Fable 5.2, Mythos 5.2; expected to affect fewer than 0.006% of Opus sessions.
  - Scope: research aimed at new ways to break widely used cryptography, including attacks on current standard algorithms, post-quantum replacements, and design of secure communication protocols.
  - Applies to all customers including the Cyber Verification Program. Affected requests will soon appear under a "cryptanalysis" category.
  - Not meant to restrict: adding encryption to an app, non-cryptographic quantum algorithms, finding bugs in cryptography code, fixing outdated cipher suites or weak random seeds, updating code to best practices.
  - May block some permitted work (designing new cryptography, overlapping math such as number theory, computational complexity). Report false positives via /feedback in Claude Code.
- Anthropic/OpenAI joint statement, 2026-12-05: separately found weaknesses in some cryptography protecting the internet while testing unreleased models; flaws in the mathematics, long existing; NIST PQC standards unaffected; no immediate public threat; unrelated to Anthropic's lattice papers; reported to US government; methods not published; both moving own PQC migration up to first half of 2027.
- NIST statement, 2026-12-03: remains confident in PQC standards; organizations should "aggressively accelerate" PQC transition; "will soon release a revised and more aggressive deprecation timeline".

## Secondary coverage
- The Hacker News 2026-12-09: consistent with changelog (models, 0.006%, carve-outs); context on NSA advisory, P-256 distrust dates, Bitsight 43.05% P-256 share (not used), MiniMax M4 restriction (reported, not used).
- Euronews/AFP 2026-12-09: Sam McCandlish quote on X (not used); Anthropic told AFP it received no NSA request to ban encryption-breaking work.
- CoinDesk 2026-12-09: says CVP members covered (consistent); cites report of labs pausing research at NSA request, contradicted by Anthropic's statement to AFP, so dropped; bitcoin price angle not used.

## Contradictions / dropped
- Euronews line "Anthropic said its AI had found weaknesses in the mathematics behind two new encryption standards" conflicts with the joint statement (NIST PQC unaffected, unrelated to lattice papers). Dropped.
- Reported NSA pause request: contested, dropped.
- Washington Post and Toledo Blade articles: not readable (paywall/empty), not used.
