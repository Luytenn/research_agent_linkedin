# Research: Hugging Face harness adapters (2026-12-09)

## Why this topic
New since the last run: Hugging Face published "Harness Adapters for All, Now!" on 2026-12-07, extending the harness-adapter work to six harnesses. Not covered in memory/topics.md (last 30 days). Engineering-automation angle: tuning open models to the agent loop they run in.

## Facts (primary: Hugging Face blog, 2026-12-07)
- Harness adapter = LoRA trained per model + harness, base weights frozen; trained with TRL's asynchronous GRPO trainer; sandboxed rollouts, proxy records tokens, verifier grades; reward favours solved attempts with fewer tool calls (bonus 0.1*clip(1 - n_calls/30, 0, 1)).
- Six Inkling 2 Mini adapters: Pi, Hermes Agent, Codex CLI, Oh My Pi, OpenCode, DeepSeek Harness.
- Pi, Terminal-Bench 2.1 (89 tasks, 3 attempts, 1-hour limit): 70.8% solved in at least one attempt vs 56.2% base.
- Pi, 4-hour limit: base reaches similar pass rate; adapter uses 38% fewer output tokens, 22% fewer tool calls.
- Hermes, SWE-bench Pro hard (50 tasks): 42 vs 36 solved in at least one of three tries; Terminal-Bench 2.1 average pass rate unchanged (60.9% both), 40% fewer output tokens on tasks both always solved.
- xhigh adapters do not transfer to lower effort: -10.6 points Terminal-Bench 2.1 at high, -17.6 SWE-bench Pro at low; "experimental previews"; Qwen4-35B-A3B adapters to ship "soon".
- LFM3-1.7B tutorial training on HF Jobs ~ $10.
- Datasets: UltraTerminal (~5k Harbor tasks), UltraTerminal Hard (~2.3k), UltraCyber (~6.5k).

## Facts (other sources)
- 2026-11-06 harness-hub post: first release (LFM2.5-24B-A2B, LFM3-1.7B, TwIL-8B; pi, opencode, hermes), safeagents reverse proxy checks every tool call in ~10-20 ms during training; LoRA rank 32.
- TRL Recipes page: 7 model recipes, r=32, 8 rollouts per task, HF Sandboxes via OpenEnv Harbor; Inkling-2-Mini all six adapters released + GGUF; Qwen4-35B-A3B none yet.
- InfoQ 2026-12-01: earlier Qwen3.8-27B round (Pi 39% -> 55% on Terminal-Bench 2.1, ~2.9K -> ~1.5K tokens). Pi creator Mario Zechner corrected HF: the gap was auto-compaction ("context overflow difference, not dropped reasoning"). HF warns not to compare across harnesses.

## Opinions (labelled as such)
- @MrNirmata (via InfoQ): specialist adapter beats merged super-adapter; "not a free lunch across harnesses".
- Author takeaways in the post (evaluate harness+model pair, efficiency as metric, pin settings) are my own synthesis.

## Not used
- Qwen4 per-adapter accuracy (wide uncertainty, unreleased); UltraCyber numbers (cwe-bench not significant); secondary aggregator headlines (explainx, mindstudio, etc.).
