# Review: 2026-12-12 ZAYA1.5-8B-Diffusion

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | pass | fact-checker agent: 25 rows, all numbers traced to Zyphra page / HF card. Fixes applied: "its own harness" -> "harnesses it chose (the same for every model)"; "Zyphra's vLLM image" -> vllm/vllm-openai:zaya; SWE-bench Pro v2 now says it leads smaller models but trails Laguna XS 2.1; hook adds Laguna XS 2.1 60.2%; added prefix caching off and 3.2 tokens/pass average. |
| Originality | pass | Own framing (serving cost vs quality, conditions for capacity planning); no copied passages. |
| Writing | pass | Hook first line, short paragraphs, 4 bullets, question, 5 hashtags, 2,956 characters. |
| Relevance | pass | AI agents / coding-agent serving. |
| Image quality | pass | 1920x1080 rendered locally; headline, two-line subtitle, 4 chips and footer fit and read well. |
| Sources | pass | Two primary (Zyphra, HF card) plus two secondary dated Dec 10-11. |

Caveats carried into the post: self-reported, unreproduced benchmarks; speedup depends on concurrency and text; decode-only measurements; no Transformers speedup.

Facebook publish (standing policy): failed, exit 1, Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST. Not retried.
