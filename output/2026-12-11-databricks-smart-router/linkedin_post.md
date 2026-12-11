At Databricks, 82% of internal coding-agent sessions ran on a frontier model. The company estimates only 12% needed the most capable one.

That gap is the pitch behind Unity Gateway Smart Router, which Databricks made available on December 9. It sits between Claude Code or Codex CLI and the models your team has approved. A lead model plans the task and pulls the results together, while cheaper models take the simpler delegated work.

The evidence, all reported by Databricks:
• A two-week randomized crossover with nearly 800 of its engineers, one week with routing and one without
• The longest sessions cost nearly half as much, and typical interactive sessions more than a third less
• Engineers opted out of fewer than 2% of sessions
• In offline tests across 17 models, task success went from 72.6% to 87.6% and cost per task from $3.61 to $0.35, compared with the best single model

The study design is the most useful part. Each engineer served as their own control, which is how you should judge any router before you trust a vendor's savings number. Databricks itself notes that most routers promise 50 to 80% savings that teams often don't see in production.

Read the docs before you switch it on:
• Every developer needs access to every candidate model the router can pick, so your approved model list becomes your routing policy
• Smart Router ignores fallback destinations, including budget-based fallbacks
• Sessions launched without the ug wrapper skip routing entirely, and GitHub Copilot isn't supported
• Savings are estimates against an Opus 5.5 or GPT-6.1 Sol baseline, and the report only covers completed work

My takeaway: the 82% versus 12% figure is worth checking in your own logs, router or not. If most of your agent spend goes to tasks a smaller model handles, run a week on, week off test with your own team before you buy anything.

How are you choosing models for coding agents today: one default for everything, or per task?

#AIAgents #ClaudeCode #DeveloperProductivity #LLMOps #SoftwareEngineering

Sources:
1. How we cut our coding agent costs by 50% in production with Unity Gateway Smart Router. Databricks Blog, 2026-12-09. https://www.databricks.com/blog/how-we-cut-our-coding-agent-costs-50-production-unity-gateway-smart-router
2. Smart Router for coding agents. Databricks documentation. https://docs.databricks.com/aws/en/ai-gateway/smart-router
3. Manage Smart Router. Azure Databricks documentation (Microsoft Learn), updated 2026-12-09. https://learn.microsoft.com/en-us/azure/databricks/ai-gateway/coding-agent-configure-smart-routing
4. Databricks says model routing cut coding-agent costs by up to 50%. AI.info, 2026-12-10. https://ai.info/news/databricks-smart-router-coding-agent-costs
