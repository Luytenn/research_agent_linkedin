# Research: auditing agent harness code when the model changes (2026-12-10)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Related but distinct: 2026-12-09 Hugging Face harness adapters (per-harness LoRAs). Trigger: Claude Code 2.1.335 (2026-12-03) added `/claude-api harness-audit`; AgentPatterns wrote it up as a pattern (reviewed 2026-12-04). Other recent candidates were already covered (Claude release notes Dec 3-9, Android blog Dec 2-9, sandbox credentials 2.1.341 in a parallel run).

## Facts (primary sources)
- Anthropic Engineering, Prithvi Rajasekaran, 2026-03-24: "every component in a harness encodes an assumption about what the model can't do on its own"; assumptions may go stale as models improve. Context anxiety (wrapping up early near believed context limit) made resets essential with Sonnet 4.5; Opus 4.5 largely removed it, resets dropped. On Opus 4.6: removed sprint construct entirely; evaluator moved to a single pass at end of run; evaluator worth its cost only beyond what the model does reliably alone. A radical first simplification could not replicate the original's performance; switched to removing one component at a time. Space of interesting harness combinations shifts rather than shrinks.
- Claude Code skills docs: `harness-audit` subcommand of bundled `/claude-api` skill flags "agent harness code written for older models, such as loop limits, subagents, or context management, and propose fixes as a diff", v2.1.335 or later. No criteria documented. Bundled skills are prompt-based.
- Claude Code changelog 2.1.335 (2026-12-03): new `/claude-api harness-audit` finds harness code written for older models and proposes fixes as a diff (changelog also lists injected reminders and session-start code, per fact-checker).
- OpenAI Developers Blog, Eric Provencher, 2026-09-11 (GPT-6 Astra): test-your-work instructions "can lead to unnecessary testing"; "Sometimes it needs a little push to keep going"; audit AGENTS.md and prompts, remove instructions written for older models.

## Secondary / opinion
- Arize AI, RL Nabors, 2026-05-07: hidden tunings (exit conditions, iteration caps, retry budgets, parsing heuristics) are bets on model behavior; iteration cap 15 vs 10-15 subtasks made Claude look like it failed long tasks; rerun multi-model evals whenever a model ships. Benchmark table has an inconsistency (39/42 vs 39/39), so its numbers are not used.
- AgentPatterns.ai (single recent source, "emerging"): findings fall into delete / narrow / add; score unchanged harness on new model first, keep change only if rerun holds; keep structural parts (sandboxing, permission gates); treat harness-audit output as proposals to test; backfires with shared multi-model harnesses, no graded eval, many removals at once.
