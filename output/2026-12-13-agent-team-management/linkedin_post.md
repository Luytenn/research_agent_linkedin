Adding more agents to a task can make them agree on the wrong answer faster.

Two studies published this month treat multi-agent systems as an organization problem, not a prompting problem.

Stanford and Northeastern researchers (Agent Sciences Research Initiative, Dec 1) let 8 small open models (Qwen3.5-9B) read each other's work while solving MathArena problems. As peer reading went from never to every turn, pairs that were both right rose from 28% to 44%. Pairs giving the same wrong answer rose from 11% to 33%. Sharing spreads good answers and bad ones.

They then borrowed structure from management research: independent explorers, small proof teams that do share, and a separate judge that only reads the record and reruns the decisive checks. On the 23 hardest ArXivMath problems with GPT-6.1 Sol, independent agents solved 35%, one coupled proof team 57%, and the full design 78%. That is about 8, 13 and 18 problems, so treat it as a signal, not a ranking.

Anthropic's Societal Impacts team (Dec 9) found the same pattern with Claude. Thirty agents reported in turn, the first four with misleading evidence. With a shared message board, Opus 5.5 stayed above 75% wrong at every position. When agents could post only their raw private signal, the group moved toward the truth. When eight assistants watched one Slack request, Sonnet 5.5 completed it exactly once only 20% of the time; an explicit owner or first-claim rule reached 100%.

What I take from both for engineers building agent systems:
- Share evidence, not conclusions. Keep exploration independent until you need agreement.
- Put the judge outside the team that did the work.
- Name an owner for every action that cannot be undone.

One more caution from the ASRI work: of 150 auto-generated harness edits that beat their parents, only 22% kept the advantage on re-evaluation. Re-run before you believe an improvement.

Both teams say these findings are early, small, and model-specific. Anthropic tested only Claude models.

How do you decide who owns what in your agent pipelines?

#AIAgents #MultiAgentSystems #LLM #SoftwareEngineering #AIResearch

Sources:
1. Agent Management Science: The New Science of Managing Agents, Agent Sciences Research Initiative (Stanford, Northeastern), 2026-12-01. https://agent-sciences.org/blog/ams/
2. The political economy of multi-agent governance, Anthropic, 2026-12-09. https://www.anthropic.com/research/multi-agent-governance
3. How decades of human management research could guide the design of AI agent teams, The Decoder, 2026-12-13. https://the-decoder.com/how-decades-of-human-management-research-could-guide-the-design-of-ai-agent-teams/
