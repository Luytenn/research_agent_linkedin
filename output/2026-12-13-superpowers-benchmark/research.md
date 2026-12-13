# Research: Superpowers plugin benchmark (2026-12-13)

## Why this topic
Published Dec 12, 2026, not covered in the last 30 days. Related to, but distinct from, HarnessTax (2026-12-12, harness overhead across CLIs) and Uber skill ablations (2026-12-09): this is a with/without ablation of a widely used workflow plugin on current models, with a model-dependent result.

## Facts (with source)
- Superpowers (github.com/obra/superpowers) is a set of skills that imposes a development process on coding agents: up-front planning, subagent-driven development, strict red-green TDD, orchestrator review. [3]
- Maintainer Jesse Vincent (Jun 15, 2026): planning/TDD/review make builds slower and costlier but are why outcomes are good; v6 targeted up to 50% faster builds, up to 60% lower cost (his own evals). [3]
- Benchmark: 42 issues, 30 from Longtail-SWE hard split (screened for mixed historical results), 12 from SWE-bench-Live (4 each Python, TypeScript, Go). [1][2]
- Codex CLI 0.174.0, high reasoning effort; GPT-6.2 Sol, GPT-6.1 Terra, GPT-6 Luna; Superpowers v7.0.2. [2]
- Superpowers run used pinned skills with explicit instruction, auto discovery disabled, "settled-requirements" patch with no interactive approval loop; test-first rules kept. [2]
- 2 draws per issue/model/workflow on Longtail-SWE, 1 on SWE-bench-Live; 432 scored runs; 60-minute coding deadline. [2]
- Pooled solve rates: Sol 65.5% -> 54.8%, Terra 56.0% -> 53.6%, Luna 27.4% -> 34.5%. [1]
- Median runtime rose for all 3 models (no figures in post). [1]
- Sol median estimated token cost per issue $0.75 -> $2.19 (incl. subagent threads, estimated from Codex rate card). [1][2]
- Author did not isolate which Superpowers step causes the effect. [1]
- Anthropic cut about 80% of Claude Code's system prompt for Fable 5 models; Tariq Shihipar: "this new class of models want a smaller system prompt" (The Decoder, Jul 2, 2026). [4]

## Opinions / interpretation
- Olson: Superpowers is "best left on the shelf if your budget allows for coding with a Sol-level model or better"; may suit smaller models; retest instruction files on each new model; specify what and what good looks like, not how. [1]
- Mine (post): treat agent instructions as code with regression tests; measure cost per solved task.

## Caveats
- Small sample, 1-2 draws, no confidence interval or significance in the post (methods mention bootstrap intervals, not reported in post).
- Only OpenAI models in Codex; author's bio lists him as an Applied AI Engineer at OpenAI.
- Non-default (patched, non-interactive) Superpowers mode.
- Olson says Anthropic removed 80% "without measurable coding-eval loss"; The Decoder does not report eval results, so the post does not repeat the no-loss claim.
