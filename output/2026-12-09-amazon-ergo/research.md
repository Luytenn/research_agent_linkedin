# Research: Amazon Ergo, a 1.1T open-weights model for agentic coding

Date (America/Lima): 2026-12-09
Category: AI Agents

## Why this topic
Not covered in memory/topics.md in the last 30 days. Ergo (released 2026-12-01 at AWS re:Invent) is Amazon's first open-weights frontier-scale model aimed at software engineering agents, with explicit Claude Code / Codex / OpenCode / Kiro compatibility. Newer 12-09/12-10 items found (Android blog, Anthropic news) were already covered by earlier runs.

## Facts (primary: Amazon / AWS / Hugging Face model card)
- Released 2026-12-01 (model card). Built by Amazon Frontier Model Research; infrastructure built from scratch in 11 months (About Amazon).
- Mixture-of-experts transformer, 1.1T total params, 55B active per token; 256 routed experts, 8 active, plus 1 shared (model card).
- Context 1,048,576 tokens; max output 128K. Text only. Always-on reasoning ("helps on hard tasks but uses more output tokens on simple ones"). Knowledge cutoff June 2026 (model card).
- Downloads: MXFP4 626 GB, MXFP8 1.17 TB, BF16 2.22 TB. SGLang and vLLM support from day one (model card).
- License: Amazon Ergo Open-Weights License, free, run/fine-tune/modify/redistribute, commercial products, subject to AUP; separate agreement only for MaaS providers above US$20M gross revenue in any 12-month period (aws.amazon.com/ergo).
- Bedrock pricing: $1/M input, $3/M output, $0.03/M cached input. 400+ output tok/s on Trainium3; Turbo mode up to 2,200 tok/s on Trainium3SR, limited preview, pricing TBA (AWS page, About Amazon).
- Internal AI SWE task: average 14.3 minutes and $1.41 per task; "50% faster than Kimi K3.1 Pro, at about 10% lower cost" (About Amazon).
- Model card benchmark rows (open weights only): FMR-Bench AI SWE 65.4 vs Kimi K3.1 Pro 58.6; DeepSWE 74.2 vs 77.9; FrontierSWE v2 31.5 vs 29.3; Terminal-Bench 4.0 46.2 vs 63.3; Terminal-Bench Science 0.1 21.3 vs 35.7; GDPval-AA 86.2 vs 89.0. Most cells are Amazon's runs; dagger cells are independent leaderboard results.
- Limitations (model card): trails the strongest closed models on first-attempt accuracy; "for long-running agentic work we recommend letting the agent test and verify its own changes"; can produce confident but incorrect answers, "including code that looks right and fails"; narrower focus.
- Bedrock: zero data retention, prompts/outputs not used for training, Nitro, zero operator access. Self-hosting shifts safeguards to the customer.

## Reporting / analysis (secondary)
- The New Stack (Frederic Lardinois, 2026-12-01): per AWS, Opus 5.5 solves the internal tasks better overall but takes 3.5x as long and costs 10x as much; Kimi K3.1 Pro beats Ergo on 8 of the 12 benchmarks AWS reports; built by Pieter Abbeel's team; context of Amazon AGI layoffs and Nova wind-down.
- Interesting Engineering (2026-12-01) and Unite.AI (2026-12-01, AI-authored) report internal-eval numbers for closed models (Opus 5.5 85.3, GPT-6 Astra 80.8); not in the model card, not used in the post.

## Opinion (editorial, in post)
- Cheap per-task cost only pays off with a verification harness; route by task; vendor-reported benchmarks need local validation.

## Contradictions noted
- About Amazon: "first or second among open-weights models compared" vs AWS page "first on four of seven" vs TNS "Kimi beats Ergo on 8 of 12". Different benchmark sets; post avoids an overall ranking claim and cites model card rows instead.
