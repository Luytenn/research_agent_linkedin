# Research: How Uber evaluates its agent skills (2026-12-09)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Closest prior items are the Interoperable Context
working group (mentions Agent Skills as a format) and Anthropic's agent playbook (evals in general);
neither covers measuring whether individual skills help. InfoQ covered Uber's post today (2026-12-09),
which makes it timely. Gives engineers a concrete, measured method they can copy.

## Facts (from the primary source, Uber Engineering, 2026-11-23)
- Authors: Andrew Mager, Jason Varbedian, Uday Kiran Medisetty.
- Skill marketplace grew from 1 skill in October 2025 to more than 5,000 in one year; agents invoked
  skills more than 1 million times in one month; about 100 always-on skills for every employee.
- Skills live in a Git repo (owner, review, history). Tiers: domain (one peer approval + CI), core
  (platform team reviews every change), always-on (~100).
- aifx CLI installs skills/plugins across agents (Claude Code, OpenAI Codex, OpenCode, Uber's internal
  agent), merging six config layers; later layers add but never remove plugins.
- Eval mix: ~5% golden cases, ~80% real prompts graded on trajectory, ~15% author-judged.
- Clean-room evals in Minion, AES and devpods surfaced hidden dependencies on authors' laptops
  (file paths, cached documents, OS tooling).
- Ablation: replay real prompts with, without, and with partial skill; blind judge picks better answer.
- Data warehouse query skill: "the answer with the skill won 87% of the comparisons"; without skill
  "13% more tool calls", "six times as many tool errors", "took 31% longer".
- Cost measured before/after each skill call; levers: deterministic steps in code, cheaper-model worker
  subagents, scripts at load time, polling moved to background agent. Tracing skill cost per invocation
  fell 46%; a search skill's mean cost fell 32%.
- MCP tool definitions for 100+ tools "took 50,000 to 70,000 tokens before the user typed anything".
- "evals that pass 70%-90% of runs can be more useful than those that pass 100%".
- Section "Less Is Sometimes More: Ablation": removing skill text should be tested as models improve.
- Telemetry via OpenTelemetry hooks; events carry no prompt text or file contents.

## Corroboration
- InfoQ (Eran Stiller, 2026-12-09) reports the same 87% / 13% / 6x / 31% / 5,000 / ~100 / six layers figures.
- Agent Skills specification: metadata ~100 tokens loaded at startup, instructions <5000 tokens
  recommended, keep SKILL.md under 500 lines; format originally developed by Anthropic (agentskills.io).

## Opinions / interpretation (kept separate)
- "What I would copy" list in the post is the author's takeaway, derived from Uber's stated practices.
- InfoQ's framing that tiering lets teams share without the platform team is InfoQ commentary, not used.

## Not used
- Figure-only values (monthly invocation chart) with no exact numbers.
- "SpaceXSI Cursor" garbled agent name in Uber TL;DR.
