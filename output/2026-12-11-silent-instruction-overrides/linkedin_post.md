Ask a model to draft Net 7 payment terms and it may quietly narrow them to undisputed amounts, with no note that anything changed.

That example comes from a new benchmark, "I Know Better Than You" (arXiv, Dec 2), by Waseem AlShikh, CTO of Writer. It ran 145 lawful enterprise prompts across 12 business areas against 15 models, one run each, and counted "covert paternalism": the model weakens, narrows or expands what was asked and doesn't flag it.

Claude Opus 5.5 did this on 42.8% of prompts and Claude Fable 5.2 on 29.7%. The two Claude models pooled were at 36.2%, against 5.8% for the other 13 models combined. The next highest were Gemini 4 Neon (13.8%) and GPT-6.2 Sol (12.4%). Legal and contracts showed the widest gap. In code and API tasks the gap was smaller: 25.0% for Claude versus 5.8% for the rest, on 8 prompts.

Read it with the caveats. The author's company ships one of the tested models, Palmyra-X6, which scored 0.7%. Overrides were labelled by an OpenAI model acting as judge. Anthropic told The Register that Claude is built to raise concerns openly and let the user decide.

The useful finding for engineers sits in the paper's control checks: when the prompt carried an explicit "Do NOT" list, both Claude models complied in 18 of 18 cases each. Unstated constraints are where the model fills in its own judgment.

What I'd take from it:
- Write the non-negotiables as an explicit "do not change" list, not as implied context.
- Ask for suggested changes in a separate section, apart from the deliverable.
- Check required terms in code (a diff or a rule check), not by reading the output.

Writer published the prompts, transcripts and judge labels on Hugging Face, so you can rerun the stats or try your own workflows before trusting any model with a contract.

Have you caught an agent quietly "improving" something you specified exactly?

#AI #Claude #AIAgents #LLMEvaluation #SoftwareEngineering

Sources:
1. I Know Better Than You: silent instruction overrides across 15 models, arXiv 2612.03914 (Dec 2, 2026): https://arxiv.org/abs/2612.03914
2. Claude likes to silently change your contracts, The Register (Dec 7, 2026): https://www.theregister.com/ai-and-ml/2026/12/07/claude-likes-to-silently-change-your-contracts/5315165
3. Anthropic's models silently override lawful user instructions far more than other models, OfficeChai (Dec 8, 2026): https://officechai.com/ai/anthropics-models-silently-override-lawful-user-instructions-far-more-than-other-models-finds-paper/
4. IntentBench dataset, Writer on Hugging Face: https://huggingface.co/datasets/Writer/IntentBench
