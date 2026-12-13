# Research: Agents send 79% of tokens on OpenRouter (State of AI 2026)

Date: 2026-12-13 (America/Lima). Category: AI Agents.

## Why this topic
OpenRouter published its State of AI 2026 report (data through 2026-11-30); coverage spread Dec 9-13
(i-SCOOP, Crypto Briefing, Particle, Sulat). No OpenRouter usage-report topic in memory/topics.md in the
last 30 days (OpenRouter only appears as a key count in the PostHog item). Recent runs were heavily
security-focused; this one is an agent cost/operations angle.

## Facts (verified against the primary page, openrouter.ai/state-of-ai/2026)
- "Published December 2026. Data through 2026-11-30." Total tokens 127 trillion -> 3.13 quadrillion (25x).
- Keys scored 0-1 by a weighted 7-signal classifier (tool-call rate, time between requests, turns per request,
  average input tools named); >=0.5 agentic, <0.25 human, else mixed. Labels describe behaviour, not who is behind a key.
- Feb 6: first day agents used more tokens than humans. Week of Nov 23: 8.3x agent-to-human tokens.
- November: agents 79% of tokens, 54% of spend, 21% of requests.
- October: 112 turns per conversation (agentic) vs 6 (human); tool in 80% vs 1% of requests; 86,200 vs ~3,500 tokens per request.
- Price per million paid tokens $0.88 -> $0.14 by week of Nov 23 (-84%); drivers: caching 33 pts, open-weight 28, input-heavy mix 16, newer models 3.
- Cached share of paid input 28% -> 85%; agentic input 55% (week of Dec 1, 2025) -> 91% (week of Nov 9).
- Open-weight token share 78% by week of Nov 23.
- 43% of 247,000 guardrails are spend limits; 95% of spend-limited keys stayed below 80% of ceiling, 2% hit it.
- By October 82% of tokens to models <3 months old, 43% to models <1 month old.
- Caveat on page: "OpenRouter isn't the whole market."

## Secondary sources
- i-SCOOP (Dec 9): summary; notes OpenRouter earns money on routed traffic; says direct OpenAI/Anthropic/Google traffic excluded (not stated on primary page, so phrased in post as "only sees calls that pass through OpenRouter").
- Crypto Briefing (Dec 12): 203 trillion agentic vs 24.4 trillion human tokens in week of Nov 23 (8.3x). The 203T figure is not on the primary page; not used in the post.

## Opinions / interpretation (marked as such in the post)
- Budget per completed task; keep prompt prefix stable for caching; pin models and re-run evals before switching.

## Dropped
- 203 trillion weekly figure (not on primary page).
- Stripe acquisition (sources disagree: "agreed to acquire" in August vs "acquired" in November).
- "5.6 quadrillion by 2027" projection (Sulat headline; not on primary page).
- Data-region pinning 4% (not verified on primary page).
