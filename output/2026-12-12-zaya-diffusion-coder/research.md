# Research: ZAYA1.5-8B-Diffusion, an open diffusion coder (2026-12-12)

## Why this topic
Released Dec 10, 2026; not covered in memory/topics.md (no prior post on diffusion LLMs or Zyphra). Relevant to AI agents and coding-agent serving cost. Android blog posts from Dec 3-10 were already covered.

## Facts (from primary sources: Zyphra page, Hugging Face card)
- Released Dec 10, 2026, Apache 2.0, weights on Hugging Face (Zyphra/ZAYA1.5-8B-Diffusion).
- 8.8B total, 1.3B active; top-1 MoE (16 experts), CCA attention; 131,072-token context; text only. Checkpoint 9.5B incl. 0.67B diffusion draft heads.
- Self-speculative: one set of weights drafts a block with one-step masked diffusion and verifies autoregressively in the same forward pass; no separate draft model. Anchor + 7 drafted tokens, 16-token mask canvas, Markov head (inspired by DSpark); training follows TiDAR setup.
- Acceptance: avg 2.2 of 7 drafts, 3.2 tokens/pass on the prompt packet; ~2.6 on new text, ~5 on repeated text, ~7 in long repeats.
- Speed (one B200, FP8, decode time only, prefix caching off, <=4,096 output tokens, 478-prompt packet): ~1,200 tok/s single request (1,215; first 48 prompts), >25,000 tok/s at 128 concurrent; speedup 2.1x (1), 1.7-1.8x (4-64), 1.4x (128).
- "The output follows the same distribution as autoregressive decoding at any temperature" (HF card).
- Transformers decodes autoregressively, no speedup; vLLM image vllm/vllm-openai:zaya with --speculative-config '{"method": "single_forward"}'.
- Evals: temp 0.6, top-p 0.95, thinking forced on; same harness per eval for every model (Hermes, Pi, Terminus-2).
- Scores: SWE-bench Verified 61.1 (Laguna XS 2.1 60.2); SWE-bench Pro v2 58.3 (Laguna 77.4, ahead of the smaller models); Terminal-Bench 2.1 27.7; 16-eval avg 49.5 level with Nemotron 3.5 Lightning; AA-LCR 57.7 vs 60.5/64.0 for smaller models.
- Trained on open-source and self-generated synthetic data, no vendor tasks; technical report to follow.

## Reported by secondary sources
- MarkTechPost (Dec 11): benchmarks "have not been independently reproduced"; gain shrinks with concurrency; no hosted API.
- RuntimeWire (Dec 10/11): SWE-bench results depend on agent software; speed is decode-only; 8.8B vs ~9.51B safetensors metadata (counting convention unclear).

## Opinions (author's, labelled in post)
- Agents re-emitting existing code may gain more (inference from acceptance data).
- Small cheap-decoding models fit high-volume, test-gated work.

## Contradictions / caveats
- Parameter count 8.8B (Zyphra) vs 9.5B checkpoint vs ~9.51B/10B metadata: explained by draft heads; post uses 8.8B as Zyphra's figure.
- Single-request speed uses 48 of 478 prompts.
