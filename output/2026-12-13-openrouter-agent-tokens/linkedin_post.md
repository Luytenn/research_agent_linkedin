On OpenRouter, agents made 21% of requests in November and sent 79% of the tokens.

That number comes from OpenRouter's State of AI 2026 report, which covers 3.13 quadrillion tokens of traffic through November 30. OpenRouter labels an API key "agentic" by how it behaves (tool-call rate, turns, time between requests), not by who runs it. By that measure, February 6 was the first day agents used more tokens than humans. In the week of November 23, they used 8.3 times as many.

The shape of an agent request explains it. In October, agentic keys averaged 112 turns per conversation against 6 for human keys, called a tool in 80% of requests against 1%, and sent about 86,200 tokens per request against about 3,500.

What kept that affordable was mostly the cache. The average price of a million paid tokens fell 84%, from $0.88 to $0.14. OpenRouter attributes 33 points of that drop to caching and 28 to the move to open-weight models. The cached share of agentic input rose from 55% to 91% over the year.

Two more findings matter if you run agents in production. By October, 43% of tokens went to models less than a month old. And 95% of spend-limited keys stayed below 80% of their ceiling.

What I take from it for engineering teams:

- Budget per task, not per call. An agent's cost lives in context resent every turn, so track tokens per completed task and cache hit rate next to your request counts.
- Keep the prompt prefix stable. System prompts, tool definitions and long instructions that change every turn defeat the cache that made agent traffic cheap.
- Pin the model and re-run your evals before switching. If many teams are on models weeks old, your agent's behaviour can change faster than your test suite.

A caveat: this is one router's traffic. It only sees calls that pass through OpenRouter, the report itself says it "isn't the whole market", and OpenRouter earns money on the traffic it measures.

Do you track cost per completed agent task, or still cost per request?

#AIAgents #LLMOps #GenerativeAI #SoftwareEngineering #CloudCosts

Sources:
1. OpenRouter, State of AI 2026 (data through 2026-11-30): https://openrouter.ai/state-of-ai/2026
2. i-SCOOP, "OpenRouter's State of AI 2026 shows agents now drive most AI tokens" (2026-12-09): https://www.i-scoop.eu/openrouter-state-of-ai-2026/
3. Crypto Briefing, "OpenRouter says agentic API keys used 203 trillion tokens in one week" (2026-12-12): https://cryptobriefing.com/openrouter-agentic-api-keys-203-trillion-tokens/
