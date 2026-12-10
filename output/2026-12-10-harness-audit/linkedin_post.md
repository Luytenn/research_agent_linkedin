Your agent harness was tuned for a model you may no longer run.

Anthropic's engineering team put it plainly in March: "every component in a harness encodes an assumption about what the model can't do on its own." Those assumptions go stale. Context resets were essential with Sonnet 4.5 because the model wrapped up early near what it thought was its context limit. Opus 4.5 largely removed that behavior, so the resets came out. On Opus 4.6 the sprint decomposition went too, and the evaluator moved from grading every sprint to a single pass at the end of the run.

Claude Code now packages that review. Since v2.1.335, /claude-api harness-audit flags harness code written for older models, such as loop limits, subagents and context management, and proposes fixes as a diff. The docs do not say how it decides what is outdated, so treat its output as proposals to test, not decisions.

This is not a Claude-only problem. OpenAI's guidance for GPT-6 Astra says instructions that told older models to test their work "can lead to unnecessary testing", while the new model sometimes "needs a little push to keep going." Arize found the same in harness code: a run that looked like Claude failing long tasks turned out to be an iteration cap of 15 sitting too close to tasks with 10 to 15 subtasks.

How to audit without breaking things:
• Score the unchanged harness on the new model first, on your own evals.
• Remove one component per run. Anthropic tried a radical simplification first, and it did not match the previous harness.
• Before you delete something, check it on your hardest tasks. It may only need narrowing.
• Ask what the new model makes possible, not only what it makes redundant.
• Keep structural parts such as sandboxing and permission gates. They protect you whatever the model can do.

Hidden constants like iteration caps and retry budgets are bets on one model's behavior. Make them visible and rerun your evals on every model upgrade.

When did you last delete a piece of your agent harness?

#AIAgents #ClaudeCode #LLMOps #SoftwareEngineering #Evals

Sources:
1. Anthropic Engineering, "Harness design for long-running application development" (2026-03-24): https://www.anthropic.com/engineering/harness-design-long-running-apps
2. Claude Code docs, Skills: work on Claude API projects (harness-audit, v2.1.335+): https://code.claude.com/docs/en/skills#work-on-claude-api-projects
3. Claude Code changelog, 2.1.335 (2026-12-03): https://code.claude.com/docs/en/changelog
4. OpenAI Developers, "Rethinking skills and prompts for GPT-6 Astra" (2026-09-11): https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
5. Arize AI, "Agent harnesses have an expiration date" (2026-05-07): https://arize.com/blog/harnesses-have-an-expiration-date/
6. AgentPatterns.ai, "Auditing agent harness code when the model changes" (reviewed 2026-12-04): https://agentpatterns.ai/patterns/agent-design/model-change-harness-code-audit/
