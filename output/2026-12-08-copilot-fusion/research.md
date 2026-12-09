# Research: GitHub Copilot Fusion and multi-model orchestration for coding agents

Date: 2026-12-08 (America/Lima). Category: AI Agents / Automation.

## Why this topic
Not covered in the last 30 days (memory/topics.md: Claude Code guardrails, Kotlin 2.5.0, prompt injection, Compose 1.13, Android 18 beta 1). New development: on 2026-12-04 Copilot Fusion was reported at the top of the Artificial Analysis Coding Agent Index v2.1. Android Studio Stingray was skipped because a separate run already drafted it (project files runs/2026-12-08-studio-stingray).

## Facts (with source)
- Copilot Fusion GA on 2026-10-28; user picks effort level Standard/High/Max, Fusion picks models and a workflow (Single, Cascade, Critique). Available on all Copilot plans in VS Code, GitHub Copilot app, Copilot CLI, JetBrains. Billed per model used at standard rates; 30% limited-time discount on paid plans. Uses only models enabled by enterprise/org policy; admins can disable models for Fusion and set it as default. [GitHub Changelog]
- At launch GitHub said Fusion Max scored 60 on the index, within two points of Claude Code with Opus 5.5 Max, at about half the API cost, half the tokens, ~40% less time. [GitHub Changelog, The New Stack] (vendor claim, index v2.0)
- HydraFusion (research preview, 2026-09-04): Critique uses an independent read-only critic from a different model family; drafter revises once. CheckpointBench: 77.5% at $8.50 vs Opus 5 77.6% at $24.10. Best results on first-turn single-prompt tasks; multi-turn future work. Offline evaluations, medium reasoning for all models. [GitHub Blog]
- Artificial Analysis Copilot page: Copilot Fusion (max) index 60, $4.13 per task (median $2.14), 29.8 min per task (median 45.6), index v2.1. [Artificial Analysis]
- Index v2.1 = equal-weight average of FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA-AA; cost = API cost at provider pricing. [AA methodology]
- daily.dev (2026-12-04): #1 of 17 agents, one point ahead of Antigravity CLI with Gemini 4 Neon; discount runs to 2026-12-31; HN reaction mostly skeptical, complaints about opacity of which model handles each turn. [daily.dev]
- FourWeekMBA (secondary): Claude Fable 5.2 in Claude Code third at 58.5. Used only to support "Gemini and Claude" just behind.

## Opinions (not presented as fact)
- The New Stack notes reduced visibility into which model did the work.
- Author's take in the post: model choice becoming runtime decision; copy the cascade pattern.

## Excluded
- "72% lower API cost, 44% less time" (exec social post, vendor figure, not verified at primary source).
- Exact Opus 5.5 cost on v2.1 ($12.61) only in secondary source; not used.
