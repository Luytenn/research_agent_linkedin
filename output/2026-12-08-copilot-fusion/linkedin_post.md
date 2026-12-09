The top coding agent on Artificial Analysis's index this week is not a model. It is a router.

On December 4, GitHub Copilot with Copilot Fusion (Max effort) was reported at the top of the Artificial Analysis Coding Agent Index v2.1: a score of 60, $4.13 in API cost and 29.8 minutes per task, just ahead of single-model agents running Gemini and Claude.

Fusion has been generally available since October 28. You do not pick a model. You pick an effort level (Standard, High or Max) and Fusion chooses a workflow per task:

• Single: one model solves the task.
• Cascade: an efficient model drafts, a quality gate accepts it or escalates to a stronger model.
• Critique: one model drafts, a read-only critic from another model family reviews, the drafter revises once.

None of these patterns is new. What is new is a mixed-model pipeline leading a public agent benchmark at a fraction of the cost. GitHub's HydraFusion research shows the trade-off: on its internal CheckpointBench, orchestration scored 77.5% at $8.50 per task versus 77.6% at $24.10 for Claude Opus 5 alone.

The fine print:

• These are benchmark results. GitHub says its best results so far are on first-turn, single-prompt tasks; multi-turn is future work.
• You lose visibility into which model wrote which change, a common complaint in early developer discussion.
• Billing is per model call at standard rates, and the 30% launch discount is time-limited.
• Fusion only uses models your enterprise and org policies allow, so model governance now shapes quality too.

My take: model choice is becoming a runtime decision, not a config value. If you run agents in CI, copy the cascade pattern first. Draft with a cheap model, gate with tests and review, escalate only when the gate fails, and log which model produced each patch.

Would you let a router pick the model for code that ships to production, or keep that choice pinned?

#AIAgents #GitHubCopilot #SoftwareEngineering #DeveloperProductivity #LLM

Sources:
1. Route and orchestrate models with GitHub Copilot Fusion, GitHub Changelog (2026-10-28): https://github.blog/changelog/2026-10-28-route-and-orchestrate-models-with-github-copilot-fusion
2. Project HydraFusion: multi-model orchestration, GitHub Blog (2026-09-04): https://github.blog/ai-and-ml/github-copilot/project-hydrafusion-frontier-quality-via-multi-model-orchestration/
3. GitHub Copilot on the Coding Agent Index, Artificial Analysis: https://artificialanalysis.ai/agents/coding-agents/copilot-cli
4. Coding Agent Index methodology, Artificial Analysis: https://artificialanalysis.ai/methodology/coding-agents-benchmarking
5. Copilot Fusion tops the Coding Agent Index, daily.dev (2026-12-04): https://daily.dev/posts/copilot-fusion-tops-the-coding-agent-index-by-borrowing-everyone-s-models-ftyh9w0fe
