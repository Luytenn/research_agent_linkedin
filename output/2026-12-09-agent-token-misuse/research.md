# Research: Google Agent Anomaly Detection adds a Token Misuse detector

Date: 2026-12-09 (America/Lima). Category: AI Agents.

## Why this topic
Not covered in the last 30 days (memory/topics.md). Recent agent topics were A2UI, Copilot Fusion,
FBI ARTEX PSA and prompt injection; none covered cost abuse or runtime oversight of agent sessions.
Primary source published 2026-12-03, docs updated 2026-12-07, press coverage 2026-12-07.

## Facts (from sources)
- [1] Google for Developers Blog, 2026-12-03, Kevin Islas: Token Misuse detector is part of Agent
  Anomaly Detection; Private Preview on Gemini Enterprise Agent Platform; on by default; ADK 2.1.0+.
- [1] "Nothing errors out, so these sessions look like normal traffic." Flat token caps rejected:
  "A token count tells you how much the agent wrote, not how useful or impactful the output was."
- [1] Patterns: token spike (e.g. output must exceed 30,000 words), recursive meta-summary,
  infinite loop. Honest power users return to source docs each turn and stop when done.
- [1] Stage 1 statistical pass on all traffic (token usage escalation across LLM calls); stage 2
  Gemini reads flagged sessions in full. ~2 minutes behind, no latency, never blocks execution.
- [1] Findings: severity, probability, plain-language explanation, recommended fixes.
- [1] Seven-hour A/B test, six simulated agents, legal document-review traffic, 106 runaway-token
  sessions: recall 29% -> 76%, precision 94% -> 98%, zero false positives on honest power users;
  other five scenarios steady. Tuned on document review; may differ for code/data-pipeline agents.
- [1] Guidance: cap single-turn output length or follow-ups without new source material; ADK
  callback can query findings via API and stop the session before its next turn.
- [2] Docs (updated 2026-12-07): Preview for allowlisted users; categories tool misuse (ASI02),
  identity privilege abuse (ASI03), cascading failures (ASI08), rogue agents (ASI10), resource
  exhaustion; requires ADK Python 2.1.0+ (2.12.0+ outside Google Cloud), OpenTelemetry tracing,
  prompt/response capture; findings in Security Command Center (Standard/Premium/Enterprise tier),
  metrics in Cloud Monitoring.
- [3] Launch post 2026-09-16: reasoning-based oversight layer; asynchronous, out of band; API for
  ADK callbacks to block tool calls or halt next turn above a threshold. (Stated ADK 1.2+ at the
  time; superseded by [1][2], which say 2.1.0+. Post uses 2.1.0.)
- [4] Help Net Security, 2026-12-07: independent summary consistent with [1].

## Opinions (mine, labelled as takeaways in the post)
- Flat per-session caps punish best users; cap valueless output instead (aligned with [1]).
- Token growth belongs next to security signals.
- Async detection needs an enforcement hook.

## Not used
- 106-session count and "six agents" detail kept out of post for length.
- Pricing: not published.
