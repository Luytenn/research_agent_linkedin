A 1.3B-active-parameter open model now reports 61.1% on SWE-bench Verified, level with the 60.2% of Laguna XS 2.1, and it writes several tokens per forward pass instead of one.

Zyphra released ZAYA1.5-8B-Diffusion on December 10 under Apache 2.0. It is a mixture-of-experts model (8.8B total, 1.3B active per token, 131K context) that drafts tokens with masked diffusion and verifies them autoregressively with the same weights, in the same pass. No separate draft model.

The speed claim is the interesting part. Zyphra measured about 1,200 tokens/s for a single request on one NVIDIA B200, up to 2.1x the same weights decoding one token at a time, and says the output follows the same distribution as autoregressive decoding. If that holds, quality is the base model's, and diffusion only changes the serving cost.

Read the conditions before you plan capacity around it:

- The gain shrinks with load: 2.1x for one request, 1.7x to 1.8x from 4 to 64, about 1.4x at 128 concurrent requests.
- It depends on the text: about 2.6 tokens accepted per pass on new text, about 7 inside long repeats. Agents that re-emit existing code may gain more than ones writing fresh prose.
- Numbers are decode time only, in FP8, prefix caching off, replies capped at 4,096 tokens, on Zyphra's own prompt packet (about 3.2 tokens per pass on average).
- Hugging Face Transformers decodes autoregressively, so no speedup there. You need the vLLM ZAYA image (vllm/vllm-openai:zaya) with the single_forward speculative config.

On quality, every score is Zyphra's own run, in harnesses it chose (the same for every model), with thinking forced on, and no independent reproduction yet. It leads the smaller models on SWE-bench Pro v2 but trails Laguna XS 2.1 there (58.3% vs 77.4%), and it trails both smaller models on long-context reasoning (AA-LCR 57.7% vs 60.5% and 64.0%). The technical report is still to follow.

My takeaway for teams running coding agents: a small model with cheap decoding is a good fit for the high-volume, verifiable work (bulk bug fixes, test-gated edits) where you can check every result. Benchmark it on your own trajectories and concurrency: score and speedup both move with harness and load.

Would you route part of your agent traffic to a small diffusion model if your tests decide what ships?

#AIAgents #LLM #OpenSource #SoftwareEngineering #MachineLearning

Sources:
1. Zyphra, ZAYA1.5-8B-Diffusion (Dec 10, 2026): https://www.zyphra.com/our-work/zaya1.5-8b-diffusion
2. Hugging Face model card, Zyphra/ZAYA1.5-8B-Diffusion: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
3. MarkTechPost, Zyphra Releases ZAYA1.5-8B-Diffusion (Dec 11, 2026): https://www.marktechpost.com/2026/12/11/zyphra-zaya1-5-8b-diffusion-release/
4. RuntimeWire, Zyphra says its open diffusion coder hits 61.1% on SWE-bench Verified (Dec 10, 2026): https://runtimewire.com/article/zyphra-says-its-open-diffusion-coder-hits-61-1-on-swe-bench-verified-with-1-3b
