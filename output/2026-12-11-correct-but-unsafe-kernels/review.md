# Review

Fact-check (fact-checker agent definition applied; each claim checked against the arXiv paper, with counts from Help Net Security):

| Claim | Source | Verdict | Note |
|---|---|---|---|
| ~1 in 17 test-passing kernels unsafe | arXiv abstract | supported | |
| 2,876 accepted, 170 (5.9%) violations | Help Net Security | supported | 170/2876 = 5.91% |
| 76 correct at triggering input; 86 only at untested inputs | Help Net Security | supported | consistent with paper's "nearly half", "half" |
| 32-bit index wraps at 8,193 tokens, 18 prompts crashed | arXiv case study | supported | model not named in post (paper says "Gemini's") |
| Prompting 3.6% -> 2.5%, not significant | arXiv RQ2 | supported | AI Weekly overstated this; not used |
| Self-review 30.5% located, 34.9% clean flagged | arXiv | supported | |
| GPT-6 Sol 6.0% vs Opus 5.5 0.4% | arXiv | supported | |
| 17 -> 6 (sanitizer, ~14% slower) -> 2 (LLM auditor) of 157 | arXiv RQ3 | supported | |
| Layout statement 2.7% -> 1.1% | arXiv | supported | |
| Caveats (Blackwell Ultra, race types, 1 GiB, few models dominate) | arXiv limitations | supported | |
| Compute Sanitizer used | arXiv + NVIDIA docs | supported | |

No unsupported numbers. Takeaways are the author's opinion, aligned with the paper's recommendations.

- Factual accuracy: pass
- Originality: pass (own angle: tests pass is a correctness signal, not a safety signal; gate per model)
- Writing: pass (hook first line, short paragraphs, 2,936 characters including sources, 5 hashtags, question, references)
- Relevance: pass (AI-written code, agent optimization loops, engineering automation)
- Image quality: pass (1920x1080, checked visually, text fits and reads well)
- Sources: pass (primary paper, secondary report, official docs)

Facebook publish: failed, exit 1, Graph API OAuthException 190/463 (Page token expired 2026-12-08 16:00 PST). Not retried.
