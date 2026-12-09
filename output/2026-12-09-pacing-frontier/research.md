# Research: pacing the frontier with pretraining loss (2026-12-09)

## Topic selection
Not covered in the last 30 days (memory/topics.md has no AI-governance or capability-measurement post). Anthropic's 2026-12-04 research post is a direct, on-record reply to OpenAI's 2026-11-22 proposal, so the debate is new and specific. The ML Kit Decisions API (Android blog 2026-12-08) was considered but a run in the project's shared files already drafted it.

## Facts (primary sources)
OpenAI, "Perplexity and Intelligence" (Jakub Pachocki, 2026-11-22):
- Log-perplexity on OpenAI's main held-out dataset (a fixed snapshot of OpenAI's internal codebase): GPT-3.5 about 0.99, GPT-4 about 0.91.
- Models below 0.8 began showing transformative capabilities in cybersecurity and mathematics; a model at about 0.76 produced notable math results.
- Extrapolates further transformative capabilities in the 0.68 to 0.70 band.
- Proposes shared evaluation norms, transparency standards, and common limits set with perplexity and other measures, not crossed until understanding and monitoring of AI behavior reaches a concrete milestone (e.g. a successor to chain-of-thought monitors).

Anthropic, "Measuring model capabilities for pacing the frontier" (Jared Kaplan, 2026-12-04):
- Shares Anthropic's pretraining loss curve; scales not comparable across labs (different codebases), only trends.
- Loss pros: single summary number, stays informative as benchmarks saturate, can forecast before RL.
- Drawbacks: large-scale RL brought large capability gains with almost no change in loss; loss can be gamed; "If pretraining is capped and RL isn't, labs will do more RL."
- Numbers: GPT-4o and o1 loss about 0.904, AECI 127 vs 142.5; o3 about 0.902, AECI 149; GPT-4.5 about 0.876, AECI 137; Claude 3.5/3.6/3.7 Sonnet near-identical loss, AECI 130/133/140. Labs' best released models within about 10 AECI points. Most Claude models this year under 1e26 FLOPs. METR estimate: OpenAI loss falling "roughly 4 to 10 times" faster since early 2026 without comparable ECI acceleration.
- Proposes tracking overall capability after training, ability to evade monitors, and AI speed-up of AI research / humans in the loop.
- "Anthropic and OpenAI have already committed to embedded evaluators."

## Secondary coverage and opinions
- Tech Times (2026-11-23): criticizes that the scores come from a private test set only OpenAI can run, no auditor or numeric cap named, tokenizer dependence. (Opinion/analysis, not used as fact in the post.)
- Let's Data Science (2026-12-04): consistent summary of Kaplan's post; notes AECI comparisons are not like-for-like (Claude at best internal settings, OpenAI public settings).

## Not used
- Misalignment audit scores (Figure 4): Anthropic labels them suggestive only.
- Secondary claims about EU AI Act / SB 53 thresholds and Microsoft AI access: not checked against primary text.
