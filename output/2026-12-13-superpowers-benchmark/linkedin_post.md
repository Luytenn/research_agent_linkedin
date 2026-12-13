A workflow plugin made the strongest model in a new coding benchmark solve fewer issues, at nearly three times the cost.

On December 12, Randal Olson published a benchmark of Superpowers, a popular plugin that gives coding agents like Codex and Claude Code a fixed process: write a design, plan, test first, then have subagents build and review. He ran Codex CLI on 42 real issues (30 from the hard split of Longtail-SWE, 12 from SWE-bench-Live) with and without Superpowers v7.0.2, at high reasoning effort.

The pooled solve rates:
- GPT-6.2 Sol: 65.5% plain, 54.8% with Superpowers
- GPT-6.1 Terra: 56.0% plain, 53.6% with Superpowers
- GPT-6 Luna: 27.4% plain, 34.5% with Superpowers

Median runtime rose for all three models. For Sol, median estimated token cost per issue went from $0.75 to $2.19.

Read it with the caveats. 42 issues, one or two draws per issue, and no confidence interval in the post, so the Terra and Luna gaps may be noise. Only OpenAI models in Codex were tested, the author works at OpenAI, and the plugin ran in a patched non-interactive mode (no approval loop), not exactly as most people use it. He also did not isolate which step causes the drop.

Still, the direction matches something Anthropic said in July: it cut about 80% of Claude Code's system prompt for its Fable 5 models, because, per Anthropic's Tariq Shihipar, this class of models wants a smaller prompt. Process written for last year's model can become friction for this year's.

What I take from it for our own agent setups:
- Treat AGENTS.md, CLAUDE.md, skills and plugins as code that needs a regression test. Rerun your evals with and without them when you change models.
- Describe what done looks like (tests, constraints, review criteria) more than how to get there.
- Measure cost per solved task, not just pass rate. A plugin that helps a small model can still be the wrong choice for a strong one.

Superpowers' maintainer has argued its planning, TDD and review steps are slower and costlier but are why outcomes are good. That is a testable claim, and the benchmark repo is MIT-licensed, so you can rerun it on your own tasks.

Have you measured your agent instructions against a plain baseline lately?

#AIAgents #CodingAgents #SoftwareEngineering #LLMEvaluation #DeveloperProductivity

Sources:
1. Randal S. Olson, "The Superpowers plugin is probably making your AI coding agent worse" (Dec 12, 2026): https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/
2. rhiever/superpowers-benchmark, README and methods: https://github.com/rhiever/superpowers-benchmark
3. Jesse Vincent, "Superpowers 6" (Jun 15, 2026): https://blog.fsck.com/2026/06/15/Superpowers-6/
4. The Decoder, "Anthropic says it cut 80 percent of Claude Code's system prompt..." (Jul 2, 2026): https://the-decoder.com/anthropic-says-it-cut-80-percent-of-claude-codes-system-prompt-because-fable-5-models-want-a-smaller-system-prompt/
