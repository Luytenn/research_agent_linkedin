Same model, similar pass rate, a bill up to 5x higher. The difference was the harness around the model.

A new study from UC Berkeley and Arena, "HarnessTax" (arXiv 2612.05657, Dec 3), ran eight models through three coding-agent harnesses: Claude Code, Codex CLI and Pi, a minimal harness with four tools. It covered four benchmarks and about 7,000 scored runs.

The headline: for a fixed model, the harness barely moved success, but it moved cost a lot. Across 36 comparisons with similar success rates, the median overhead was 1.33x. The worst case was 5.1x (GPT-5.6 Luna on SWE-bench Lite, Claude Code vs Pi). With Claude Fable 5 on Terminal-Bench 4.0, Claude Code cost 2.1x what Pi did, with no statistically detectable success gap. In 17 of 21 comparisons, the model vendor's own harness cost more than Pi, and it never showed a detectable success lead over the best alternative.

Where the money goes:
- Fixed context re-sent on every call. On SWE-bench Lite with Fable 5, instructions and tool definitions explained 94% of Claude Code's extra cost. 18 of its 23 tools were never called, yet their definitions were 31% of the cost.
- Accumulated context on long tasks: 51% of the extra spend on Terminal-Bench 4.0.
- Features switched on by default. Subagents in Codex raised cost 3.0x on Terminal-Bench 2.0 and 14.2x on Terminal-Bench Science, with no detectable success gain.

Not every saving is free. Capping tool output at 2,000 tokens cut cost 14% to 26% with success steady. Compacting context earlier did the opposite: cost rose 1.47x to 1.70x, and at a 64.8K-token threshold success fell 13% to 24%.

Caveats matter: these are public benchmarks the models may have seen, cost excludes sandbox compute, and the authors did not measure user experience, safety or real sessions. A heavier harness may earn its keep on your codebase. The point is to measure it rather than assume it.

Practical takeaways:
- Benchmark two or three harnesses with the same model on tasks from your own repos, and report cost per solved task, not just pass rate.
- Audit what each call carries: unused tools, MCP servers, long instructions.
- Test subagents and compaction one change at a time before making them the default.

Which part of your agent setup have you actually measured for cost?

#AIAgents #CodingAgents #LLMOps #ClaudeCode #DeveloperProductivity

Sources:
1. HarnessTax: How Much Does the Harness Matter for Coding Agents? (arXiv 2612.05657, Dec 3, 2026) https://arxiv.org/abs/2612.05657
2. The harness tax: your coding agent could be paying 5x for the same answer (AI Accelerator Institute, Dec 11, 2026) https://www.aiacceleratorinstitute.com/the-harness-tax-your-coding-agent-could-be-paying-5x-for-the-same-answer/
3. HarnessTax Study Finds Coding Agent Harnesses Shift Cost More Than Success (Let's Data Science, Dec 9, 2026) https://letsdatascience.com/news/harnesstax-study-finds-coding-agent-harnesses-shift-cost-mor-30aefd9c
