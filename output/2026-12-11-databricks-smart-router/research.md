# Research: Databricks Unity Gateway Smart Router for coding agents

Date: 2026-12-11 (America/Lima). Category: AI Agents.

## Why this topic
Not covered in the last 30 days (memory/topics.md has no model-routing or agent-cost topic). Published Dec 9, 2026, with a randomized crossover study, which is unusual evidence for a vendor cost claim. Relevant to Claude Code and Codex users.

## Facts (from sources)
- Databricks Blog, 2026-12-09, "The Databricks AI Product and Engineering Team": Smart Router "now available through Unity Gateway"; works out of the box with Claude Code and Codex. [1]
- Two-week randomized crossover study, nearly 800 engineers, one week with routing and one without; "every engineer served as their own control". [1]
- Longest sessions "cost nearly half as much"; typical interactive sessions "more than a third less"; opt-outs in "fewer than 2% of sessions". [1]
- "82% of sessions ran on a frontier model even though only 12% of sessions demand the most capable model." [1]
- "neither developer feedback nor workflow metrics showed any measurable drop in code quality or productivity" (metrics not named). [1]
- Offline, 17 latest models: task success 72.6% -> 87.6%, cost per task $3.61 -> $0.35. [1]
- Public benchmarks (Terminal-Bench 4.1, SWE Atlas Q&A): 30.2 points above the frontier at 71% lower cost than Opus 5.5; 43% of tasks to open-weight models in Claude Code, 38% in Codex. [1]
- Blog notes most routers "promise 50 to 80% savings" but teams often don't see real savings in production. [1]
- Docs: lead model plans and integrates; cost-efficient models handle simpler tasks; requires workspace in supported region, Claude Code 2.1.290+ or Codex CLI 0.171.0+ via `ug`, EXECUTE on every candidate model; `/smart-router usage` gives estimated savings, only for completed work. [2]
- Manage Smart Router (Azure Databricks, updated 2026-12-09): GitHub Copilot not supported; ignores fallback destinations including budget-based fallbacks; at most 128 candidate models per request; sessions launched without `ug` don't use it; savings baselines GPT-6.1 Sol (Codex) and Claude Opus 5.5 (Claude Code); developers can turn routing off for their sessions. [3]
- AI.info, 2026-12-10: all evidence is Databricks-reported; "up to 50%" is a ceiling; both sources AI.info checked are Databricks pages. [4]

## Opinions / interpretation
- AI.info and AI Agent News caveat: vendor-only evidence, measure on your own workloads.
- Post's own view: crossover design is the right way to evaluate routers; the 82% vs 12% gap is worth checking in your own logs.

## Not used
- X post by Yuchen Jin (social media, "~66% fewer task failures"): not in the primary blog text retrieved, dropped.
- Release status (preview vs GA): no source states it, so the post says "made available".
