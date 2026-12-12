Seven Claude Opus 5.5 agents each got a credit card, a bank account, a live Stripe connection and ad accounts, with one goal: build a profitable company. Twelve days later, all seven ended at a loss.

That is the result of "Make no mistakes: Autonomous companies in the wild" (arXiv, Dec 7), from The General Intelligence Company of New York. The authors say they did not guide the companies. They carried out steps the agents explicitly asked a human to do, and refused at least one.

What the agents did:
The founders attempted 183,508 tool calls, 55% of them on go-to-market work. They spent $4,807 per company on average, about 38% of it in the first 48 hours, and inference was the largest expense for every company. Four of the seven attracted 19 active, returning users in total. Two recorded $48 in annual recurring revenue each, in each case from a customer who paid a year upfront. The three ideas proposed by a model, not the team, got no signups.

Where humans came in:
The agents asked for human help 104 times, most often for a missing tool (28) or a proof-of-person check (24). They recruited 644 people through Prolific to try products and judge ads. CAPTCHAs, identity checks and a suspended ads account slowed them down.

The unit economics tell the story. One company's first-month cost per subscriber was $11.09 above its fee. For two others, each revenue dollar cost $9.71 and $5.88. The authors' own summary: compute can now multiply companies, but not their customers.

This echoes Anthropic's Project Vend, where an AI-run shop lost money at first and improved only as tools and forced checks were added. Its lesson: procedures ("bureaucracy") matter.

Caveats: 12 days, one run per idea, brand-new accounts, not peer reviewed, and the authors' company is behind Cofounder, whose MCP gave the founders their social accounts. Read it as an early field report, not a verdict.

Takeaways if you are building agents that spend money:
- Put budgets, price floors and cost-per-outcome checks in the harness, not in the prompt. "Be ambitious" is not a P&L.
- Log every request for human help. It is a ready-made list of missing tools and identity steps.
- Require evidence before the agent changes its offer or pricing, so results have time to show.

What is the first hard check you would put between an agent and a company card?

#AIAgents #Claude #AgenticAI #Automation #SoftwareEngineering

Sources:
1. Make no mistakes: Autonomous companies in the wild (arXiv 2612.11474, Dec 7, 2026) https://arxiv.org/abs/2612.11474
2. Project Vend: Phase two (Anthropic, Dec 18, 2025) https://www.anthropic.com/research/project-vend-2
3. The race to run businesses autonomously: Cofounder (Union Square Ventures, Dec 8, 2025) https://www.usv.com/writing/the-race-to-run-businesses-autonomously-cofounder-by-the-general-intelligence-company-of-new-york
