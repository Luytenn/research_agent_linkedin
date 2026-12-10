Amazon just open-sourced the weights of a 1.1-trillion-parameter coding model, and its own model card tells you to let the agent check its own work.

Amazon Ergo launched at AWS re:Invent on December 1. It is a mixture-of-experts model with 55B parameters active per token, a 1M-token context window and up to 128K output tokens. It is text only and always reasons. The weights are on Hugging Face under the Amazon Ergo Open-Weights License (commercial use allowed under an acceptable use policy; large model-as-a-service providers need a separate agreement), with SGLang and vLLM support from day one.

The pitch is economics, not a leaderboard crown. On Bedrock it costs $1 per million input tokens and $3 per million output tokens, at 400+ output tokens per second on Trainium3. On Amazon's internal software engineering eval, Ergo averaged 14.3 minutes and $1.41 per task, and Amazon says Opus 5.5 solves those tasks better but takes about 3.5x as long and costs about 10x as much.

The model card is refreshingly honest. Kimi K3.1 Pro still beats Ergo on several rows, for example Terminal-Bench 4.0 (63.3 vs 46.2) and DeepSWE (77.9 vs 74.2). Ergo trails the strongest closed models on first-attempt accuracy, can produce "code that looks right and fails", and Amazon recommends letting the agent test and verify its own changes.

What I take from this as an engineer:
- A cheaper model only saves money if your harness catches its mistakes. Tests, linters and review gates are what turn $1.41 per task into real savings.
- Route by task. A fast open model for well-tested, bounded changes; a stronger model for ambiguous, first-attempt-critical work.
- Self-hosting is now realistic for some teams (the MXFP4 checkpoint is 626 GB), but then guardrails and data protection are your job, not the vendor's.
- Every benchmark here is vendor-reported. Run it on your own repo before you switch.

Would you route part of your agent workload to an open-weights model if the verification loop was solid?

#AI #AIAgents #OpenSource #SoftwareEngineering #LLM

Sources:
1. Amazon Ergo model card, Hugging Face: https://huggingface.co/Amazon-FMR/Ergo
2. Amazon Ergo product page, AWS: https://aws.amazon.com/ergo
3. Introducing Amazon Ergo, About Amazon: https://www.aboutamazon.com/md/amazon-ergo
4. AWS launches Ergo, a 1.1T open-weights model built to take on Kimi and DeepSeek, The New Stack: https://thenewstack.io/?p=22845134
