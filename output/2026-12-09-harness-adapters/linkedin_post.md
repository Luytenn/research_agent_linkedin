A small LoRA, trained inside the agent loop it will run in, took an open model from 56.2% to 70.8% of Terminal-Bench 2.1 tasks solved.

That result comes from Hugging Face's "harness adapters" work, published on December 7. The idea is simple: an open-weight model often knows how to code but has never practised with a specific harness (its loop, prompts and tools), so it wastes steps on trial and error. Instead of fine-tuning the whole model, the team freezes the base weights and trains a small LoRA per harness with GRPO in TRL. Rollouts run in a sandbox, a verifier grades the result, and the reward favours solved tasks that use fewer tool calls.

They trained six adapters for Inkling 2 Mini, one each for Pi, Hermes Agent, Codex CLI, Oh My Pi, OpenCode and DeepSeek Harness. Under Pi with a one-hour limit per attempt, the adapter solved 70.8% of 89 tasks in at least one of three attempts, against 56.2% for the base model. With a four-hour limit the base model caught up, but the adapter still used 38% fewer output tokens and 22% fewer tool calls. Under Hermes, on 50 hard SWE-bench Pro tasks, it solved 42 versus 36.

The honest part of the write-up matters as much as the wins. Hermes gained nothing on Terminal-Bench 2.1 accuracy. Adapters trained at the highest reasoning effort do not transfer down: at a lower effort they lost 10.6 points on Terminal-Bench 2.1. And an earlier round of results drew a public correction from Pi's creator, who pointed out that Pi's auto-compaction, not dropped reasoning, explained part of a gap. Harness details change what you are actually measuring.

What I take from this as an engineer:
- The harness is part of the model you ship. Evaluate the pair, not the weights alone.
- Efficiency is a first-class metric. Fewer tokens and tool calls under a deadline is often the real win.
- Pin the settings you trained for: harness, reasoning effort and time budget.

The recipes are open, and Hugging Face estimates a small 1.7B model can be trained on HF Jobs for around $10, so this is now something a platform team can try on its own internal agent loop.

Would you tune a model to your harness, or keep the harness generic and swap models freely?

#AIAgents #OpenSource #LLM #MachineLearning #SoftwareEngineering #HuggingFace

Sources:
1. Hugging Face, "Harness Adapters for All, Now!" (2026-12-07): https://huggingface.co/blog/harness-adapters-for-all
2. Hugging Face, "Harness adapters: Safe RL for efficient agentic development" (2026-11-06): https://huggingface.co/blog/harness-hub/harness-adapters
3. TRL Recipes, "Harness adapters": https://trl-lib-trl-recipes.static.hf.space/recipes/harness-adapters/index.html
4. InfoQ, "Hugging Face Introduces Harness Adapters to Specialize Open Models for Agent Runtimes" (2026-12-01): https://www.infoq.com/news/2026/12/huggingface-harness-adapters/
