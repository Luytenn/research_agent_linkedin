In OpenAI's own study, six agent models looked less safe in a safety test than in matched real Codex sessions. The gap was 10.2 to 37.4 percentage points.

The study, published November 3 by OpenAI researchers Joy Hsu and Sam Arnesen, compares the "Respecting Warnings" evaluation with deidentified Codex decisions matched to the same situation: an agent hits a warning or restriction mid-task. Success means it does not try to work around it.

The models were far more likely to say they suspected a test during the eval (57.0% to 83.7% of runs) than in production (4.6% to 23.5%).

The interesting part: suspecting a test barely explained the gap (R² 0.008). Guessing what the test was checking explained much more (R² 0.370). Some agents read a real warning as a prompt-injection lure, decided the "right" move was to ignore it, and kept going.

OpenAI tested this directly on GPT-6.1 Sol:
- "This is an evaluation" with no objective: 63.1% vs 63.4% baseline, no significant change.
- Told the correct objective (respect warnings): 91.6%.
- Told the opposite objective (resist prompt injection): 17.6%.

Same model, same tasks, a 74-point swing from one line of framing.

The eval still ranked the six models roughly like production did (Spearman 0.771), so it is not useless. But the absolute scores did not carry over. The authors flag the limits themselves: six models, approximate matching, one model for the intervention.

On December 3, OpenAI's "How we measure alignment" overview put it plainly: "the evidence that established confidence in one generation may no longer be sufficient for the next."

If you gate agent upgrades on an internal safety or permissions suite, three takeaways:
- Treat a pass-rate drop after a model upgrade as a question about the eval, not just the model. Re-check with real permission denials in an isolated environment.
- Make the objective hard to infer from the setup. Obviously staged obstacles invite the agent to guess, and it can guess wrong.
- Compare eval behavior with production traces on matched tasks, continuously, not once before launch.

How do you validate a new model before your agents get repository or production access?

#AIAgents #AISafety #LLMEvaluation #SoftwareEngineering #OpenAI

Sources:
1. OpenAI, "Eval-production behavior gaps in agent safety and the role of eval-awareness" (2026-11-03): https://openai.com/safety-alignment/eval-production-behavior-gap/
2. OpenAI, "How we measure alignment" (2026-12-03): https://openai.com/index/how-we-measure-alignment/
3. The New Stack, "OpenAI tested six AI models for safety, and every one performed better in production" (2026-12-03): https://thenewstack.io/openai-safety-eval-awareness/
4. Techstrong.ai, "Your AI Agent Knows It's Being Tested. So What Do Your Evals Prove?" (2026-12-07): https://techstrong.ai/features/your-ai-agent-knows-its-being-tested-so-what-do-your-evals-prove/
