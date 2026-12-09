OpenAI and Anthropic now agree that frontier AI may need speed limits. They disagree on what the speedometer should be.

On November 22, OpenAI chief scientist Jakub Pachocki published OpenAI's pretraining loss trend back to GPT-3.5: about 0.99 log-perplexity for GPT-3.5, about 0.91 for GPT-4, and transformative cyber and math abilities once models fell below 0.8. He proposed that labs agree on common limits, set with perplexity and other measures, that nobody crosses until the ability to monitor AI behavior reaches a concrete milestone.

On December 4, Anthropic's Jared Kaplan replied with Anthropic's own loss curve and a clear "useful, but not enough." The two curves come from different internal codebases, so only the trends can be compared, not the numbers.

Kaplan's case against loss as the main gate:

• It misses reinforcement learning. Large-scale RL brought big capability gains with almost no change in loss. GPT-4o and o1 sit at about the same loss (0.904), yet Anthropic's internal capability index puts o1 at 142.5 versus 127.
• It can be gamed. Training schedules, objectives or data shifts can raise measured loss without weakening the final model.
• A cap on pretraining alone pushes labs toward more RL, which Kaplan considers potentially riskier.

His alternative is a dashboard instead of a single number: overall capability after all training, whether models can evade monitors, and how much AI is speeding up AI research with humans still in the loop. Both labs have also committed to embedded evaluators.

Why this matters if you build software, not models:
1. A model's benchmark jump can come from post-training alone. Re-evaluate your prompts and agent guardrails on every model upgrade.
2. One headline metric hides more than it shows. The same applies to the eval suite you use to choose a model.
3. Independent evaluation is becoming part of how frontier labs plan to operate.

Which would you trust more as a safety gate: one number that is easy to track, or a set of capability tests that is harder to game but harder to agree on?

#ArtificialIntelligence #AISafety #Anthropic #OpenAI #LLM

Sources:
1. Measuring model capabilities for pacing the frontier (Anthropic, 2026-12-04): https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
2. Perplexity and Intelligence (OpenAI, 2026-11-22): https://openai.com/index/perplexity-and-intelligence/
3. OpenAI's Jakub Pachocki proposes AI scaling limits scored on private test only OpenAI can run (Tech Times, 2026-11-23): https://www.techtimes.com/articles/331307/20261123/openais-jakub-pachocki-proposes-ai-scaling-limits-scored-private-test-only-openai-can-run.htm
4. Anthropic shares pretraining loss curve and weighs loss as pacing metric (Let's Data Science, 2026-12-04): https://letsdatascience.com/news/anthropic-shares-pretraining-loss-curve-and-weighs-loss-as-p-2f525f45
