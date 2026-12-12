65% of companies say they can stop an AI agent immediately. Only 6% say they can watch it, catch it going wrong, and undo what it did, across most or all of their agents.

That gap comes from a new EY survey on agentic AI, run with Oxford Economics: 1,754 senior leaders at organizations already using agents, 25 countries, fieldwork July 17 to August 19, 2026.

The headline numbers:
41% let agents make or approve material business decisions.
99% had at least one agent issue or near miss in the past 12 months that needed intervention. 53% had one with potential impact, such as data exposure.
52% apply live monitoring to most or all agents.

EY's "chain of control" works like a funnel: 26% meet its monitoring bar (live monitoring with audit logs), 11% also detection, and 6% also recovery, meaning a defined process to halt and roll back incorrect actions.

Those 6% report agent errors taking effect less often (23% vs 38%) and time or cost savings more often (64% vs 39%). EY itself says this is self-reported, unweighted and correlational, not an audit of whether the controls work. Severity was not measured.

For engineers, the useful part is the distinction. A kill switch stops the next action. It does nothing about the payment already sent or the record already overwritten. EY's own advice: where an action can be reversed, test the rollback; where it cannot, define when human approval is required before execution, and test how to contain the impact, notify those affected and put things right.

What I would build into an agent before giving it write access:
• Classify every tool by reversibility, and gate the irreversible ones behind approval.
• Make reversible writes undoable by design: staged changes, idempotent operations, compensating actions, a log of what the agent changed.
• Record every human intervention and near miss as a structured event, so your near-miss count is data, not memory.
• Run a rollback drill on a real agent, the way you rehearse incident response.

Does your agent platform have an undo path, or just a stop button?

#AIAgents #AgenticAI #SoftwareEngineering #AIGovernance #Observability

Sources:
1. EY newsroom, "EY survey: Organizations with connected AI agent controls more likely to report greater savings and to reinvest in growth" (Dec 3, 2026): https://www.ey.com/en_gl/newsroom/2026/12/ey-survey-organizations-with-connected-ai-agent-controls-more-likely-to-report-greater-savings-and-to-reinvest-in-growth
2. EY Insights (funnel stages and 23% vs 38%), "The agentic AI paradox: Control isn't a brake, it's an accelerator" (Dec 3, 2026): https://www.ey.com/en_gl/insights/ai/the-agentic-ai-paradox-control-isnt-a-brake-its-an-accelerator
3. Fortune, "41% of companies let AI agents approve major decisions. Only 6% can reliably catch and undo mistakes" (Dec 11, 2026): https://fortune.com/2026/12/11/ai-agents-ey-survey-near-misses-controls/
