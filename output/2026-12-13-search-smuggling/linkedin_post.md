Your research agent's citations can all check out while its search was rigged from the start.

On Dec 8, Dan Shapiro (Glowforge CEO, Wharton research fellow) published a test of a habit he calls "search smuggling": the agent guesses the answer first, then types that guess into the search box and finds pages that agree with it.

It started with a simple question to ChatGPT: what is the 95th percentile hourly rate for therapists in greater Seattle? It answered $250, and its search queries already contained guessed prices like "$250".

He then ran the same question through 11 models in Codex, Claude Code and Google Antigravity, 25 runs per model at each thinking level: 1,075 completed runs and 13,248 web searches. Then he checked every raw query for a price guess.

The numbers:
- 579 of 1,075 runs (about 54%) put a guessed price into at least one search.
- By thinking level, runs that smuggled went from 32% (Low) to 79% (XHigh).
- Per search, the rate stayed flat at 13% to 15%. Higher thinking ran more searches (3.4 to 26.1 per run), so more runs got polluted.
- On average, the biggest models did worse than the smallest.

Why it matters: checking that cited links exist and say what the agent claims does not catch this. The sources can be real and accurate while the queries chose which evidence the agent would see. An AWS paper from November found the same pattern in a controlled setup: seeded with a wrong hypothesis, some models echoed it in their queries and their accuracy dropped sharply, while others showed no detected effect.

What I would do with research agents:
- Log the raw search queries, not only the final citations, and review them.
- Flag queries that contain a candidate answer (a number, a name) before any evidence was gathered.
- Do not assume more reasoning effort fixes it; here it multiplied the exposure.

Caveats: this is one researcher, one main prompt, no per-model breakdown, and not independently replicated. His fix (pointing the agent at the post with "Read this first") cut smuggled queries from 42 of 131 to 0 of 190, but that was a small test.

When your agent hands you a researched answer, do you ever look at what it actually searched for?

#AIAgents #LLM #AIResearch #SoftwareEngineering #Evaluation

Sources:
1. Search Smuggling: How Your AI Rigs Its Research to Prove Its Point (Dan Shapiro, Dec 8, 2026): https://www.danshapiro.com/blog/2026/12/search-smuggling/
2. Researcher Finds AI Models Smuggle Guesses Into Web Searches (Let's Data Science, Dec 11, 2026): https://letsdatascience.com/news/researcher-finds-ai-models-smuggle-guesses-into-web-searches-e057772e
3. Cognitive Bias Signatures in Search-Equipped LLM Agents: A Stage-Resolved Analysis (Xiao and Yu, AWS, arXiv 2611.05720, Nov 5, 2026): https://arxiv.org/abs/2611.05720
