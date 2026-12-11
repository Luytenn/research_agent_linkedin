# Sources

1. recall-eval: a benchmark for coding-agent memory. Hugging Face blog, published 2026-12-09. https://huggingface.co/blog/recall-eval
   Key: 676 questions, six sets, BM25 top 30 misses 19-33% on coding sets, sharegpt 96% vs 97% ceiling, funes 1.14.0 82-92% (tuned on dataset), reply size metric.
2. huggingface/recall-eval dataset card. Hugging Face, no date shown (funes-memory sessions 2026-06-19 to 2026-10-14). https://huggingface.co/datasets/huggingface/recall-eval
   Key: Apache-2.0, fields, found definition, score.py standard library only, metrics.
3. huggingface/funes. GitHub, no release date shown. https://github.com/huggingface/funes
   Key: durable memory for coding agents (Claude Code, Codex, pi, Hermes), Lance storage, vector + BM25 fusion with reranking, Apache 2.0.
