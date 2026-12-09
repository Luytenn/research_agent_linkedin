Uber's agents invoked internal skills more than 1 million times in one month. The interesting part is how Uber checks whether each skill actually helps.

Uber Engineering published how it evaluates its shared skill catalogue, which grew from 1 skill in October 2025 to more than 5,000, with about 100 "always-on" skills enabled for every employee. Skills live in a Git repo with owners, review and history, and run across Claude Code, Codex, OpenCode and Uber's own agent.

The core test is an ablation. Uber replays real prompts with the skill, without it, and with parts of it removed, in an isolated environment rather than on the author's laptop. A blind judge picks the better answer without knowing which run used the skill.

For a data warehouse query skill, the answer with the skill won 87% of comparisons. Sessions without it made 13% more tool calls, had six times as many tool errors and took 31% longer.

Comparing final answers is not enough, so Uber also grades the trajectory: did the agent call the right skills and tools in the right order? Most eval cases (about 80%) are real prompts graded this way.

Cost gets the same treatment. Uber measures spend before and after each skill call, then pulls levers such as running deterministic steps in code instead of model turns and handing work to subagents on cheaper models. After one round of changes, a tracing skill's cost per invocation fell 46%. Uber also notes that loading 100+ MCP tool definitions up front took 50,000 to 70,000 tokens before the user typed anything.

What I would copy for any team writing SKILL.md files:
• Test each skill against a no-skill baseline, not only against expected outputs.
• Run evals in a clean environment to catch hidden local paths and cached files.
• Treat a 100% pass rate as a warning: Uber says evals passing 70% to 90% of runs can be more useful.
• Ablate your own instructions. As models improve, removing text can help.

Are you measuring whether your agent skills help, or only whether they run?

#AIAgents #AgentSkills #ClaudeCode #SoftwareEngineering #DeveloperProductivity

Sources:
1. Uber Engineering, "How Uber Evals 1 Million Agent Skill Invocations a Month" (2026-11-23): https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/
2. InfoQ, "How Uber Tests Whether Agent Skills Improve Results" (2026-12-09): https://www.infoq.com/news/2026/12/uber-agent-skills/
3. Agent Skills specification (progressive disclosure, SKILL.md guidance): https://agentskills.io/specification
