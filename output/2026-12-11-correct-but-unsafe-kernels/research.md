# Research: Correct but Unsafe, safety violations in LLM-generated CUDA kernels

Date: 2026-12-11 (America/Lima)
Category: AI Agents
Why this topic: not covered in the last 30 days (no CUDA/kernel entry in memory/topics.md). Related but distinct from the 2026-12-09 patch-quality post: this is about memory and thread safety in code that passes tests, with measured mitigations.

## Facts (from the primary paper, arXiv:2612.06798v1, submitted 2026-12-04, all authors NVIDIA)
- Eight models: Claude Opus 5.5, GPT-6 Sol, Gemini 3.1 Pro, gpt-oss-120b, DeepSeek V4 Pro, Kimi K3, GLM-5.3, Qwen3.5-397B. Benchmarks: SOL-ExecBench (201 tasks, main) and CUDABench (500 tasks); FlashInfer-Bench also a kernel source.
- Oracle: NVIDIA Compute Sanitizer 2025.4.1 (memcheck, initcheck, racecheck, synccheck) plus directed trigger inputs.
- About 1 in 17 test-passing kernels unsafe; nearly half still return correct outputs; about half of violations at untested inputs.
- Prompt experiment: default 15/417 (3.6%) vs favorable 12/479 (2.5%); no prompt factor detectable (Holm-adjusted p >= 0.57).
- Self-review: located 30.5% of own violations (6.3% random line), flagged 34.9% of clean kernels; with a hint 42.7% located, 90.1% of clean flagged.
- Loop mitigation (GPT-6 Sol, 157 loops): 17 unsafe finals -> 6 (sanitizer on tested inputs, ~14% speed cost, 0.863x) -> 3 (adversarial shapes) -> 2 (LLM auditor).
- Stating the legal input space: violations beyond published workloads 2.7% -> 1.1% (OR 0.40).
- Unsafe kernels 0.92x latency of clean (CI 0.75-1.10): no detectable speed benefit.
- GPT-6 Sol odds of violation ~21x Claude's (CI 7.4-59.3); 6.0% vs 0.4% of admitted kernels.
- Case study: attention block for Qwen3-8B, 32-bit score index wraps at 8,193 tokens (one past largest workload); full model crashed on all 18 prompts 8,193-32,768 tokens. Paper says "Gemini's"; Help Net Security names Gemini 3.1 Pro. Post does not name the model.
- Limitations: misses races in global/tensor memory and Blackwell async-ordering bugs; racecheck partial; inputs within 1 GiB; weighted precision ~96.5%; main results on Blackwell Ultra (sm_103), H100 replication; few models dominate counts; possible benchmark contamination.
- Recommendations: sanitizer not replaceable by more shapes; check beyond tested inputs; state legal inputs; check every round; low-noise checks, timeouts as unknown; safe kernel languages.

## Facts (Help Net Security, 2026-12-10)
- 2,876 accepted kernels, 170 (5.9%) confirmed violations; 76 correct at triggering input; 86 only at untested inputs.
- Production optimization framework: 2 of 12 "best" kernels had a confirmed violation.

## Facts (NVIDIA Compute Sanitizer docs v2026.3.0)
- memcheck: out-of-bounds/misaligned accesses; racecheck: shared-memory hazards; initcheck: uninitialized global memory reads; synccheck: invalid sync primitives.

## Opinions
- AI Weekly editor's note (not used): sanitizer sweeps and per-model unsafe-rate budgets.
- Takeaways in the post are the author's own, derived from the paper's recommendations.

## Contradiction found
- AI Weekly summary says asking for safe code "lowered the overall rate to 2.5%". The paper says the change from 3.6% to 2.5% is not significant. Post follows the paper.
