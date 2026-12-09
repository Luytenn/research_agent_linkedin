# Review: 2026-12-09 Uber agent skill evals

## Fact-check (fact-checker agent definition, against fetched primary sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| More than 1 million skill invocations in one month | [1] | supported | verbatim "more than 1 million times in just one month" |
| 1 skill (Oct 2025) to more than 5,000 | [1] | supported | also [2] |
| About 100 always-on skills for every employee | [1] | supported | also [2] |
| Skills in a Git repo with owners, review, history | [1] | supported | |
| Runs across Claude Code, Codex, OpenCode, Uber's own agent | [1] | supported | [2] lists Claude Code, Codex, OpenCode "and others" |
| Ablation: with, without, partial skill; isolated env; blind judge | [1] | supported | [2] quotes "without knowing which one used the skill" |
| 87% win, 13% more tool calls, 6x tool errors, 31% longer (warehouse skill) | [1] | supported | verbatim; matches [2] |
| Trajectory grading; ~80% of eval cases are real prompts | [1] | supported | mix 5/80/15 |
| Cost measured before/after; levers code + cheaper subagents | [1] | supported | |
| Tracing skill cost per invocation fell 46% | [1] | supported | post says "after one round of changes", not tied to a single lever |
| 100+ MCP tool definitions took 50,000-70,000 tokens up front | [1] | supported | verbatim |
| Evals passing 70%-90% can be more useful than 100% | [1] | supported | verbatim |
| Removing text can help as models improve | [1] | supported | "Less Is Sometimes More: Ablation" |
| Clean environment catches local paths / cached files | [1] | supported | Minion/AES/devpods |
No numbers without a source. No contradictions between [1] and [2]. Fixed during review: the 46% figure
was first worded as caused by two specific levers; reworded because the source does not attribute it.

## Checklist
- Factual accuracy: pass
- Originality: pass (own synthesis and takeaways; no copied paragraphs)
- Writing quality: pass (hook first line, short paragraphs, 4 takeaways, question, 5 hashtags, 2,513 chars)
- Relevance: pass (AI agents, Claude Code, engineering automation)
- Image quality: pass (1920x1080, headline/subtitle fit, chips and footer readable; checked visually)
- Source validity: pass (primary engineering blog + InfoQ + spec)
