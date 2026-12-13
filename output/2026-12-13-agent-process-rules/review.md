# Review: 2026-12-13 Coding agents and process rules (arXiv 2612.12229)

## Fact-check (fact-checker method)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Posted on arXiv Dec 8 | [1] | supported | v1 2026-12-08 00:07 UTC |
| Researchers from U. Alberta, Microsoft, GitHub | [2] | supported | also Amii, Stony Brook |
| 771 rules from 51 instruction sources (skills, system prompts, .md files, user instructions) | [1][2] | supported | |
| GPT-5.6-Luna + Qwen/GLM/DeepSeek Flash models, mini-SWE-agent, 100 SWE-bench Pro tasks | [2] | supported | |
| 14 mandatory rules scored | [2] | supported | |
| Gemini-3.5-Flash judge, ~90% agreement with author on hand-checked sample | [2] | supported | App. E.2, 110 trajectories |
| Adherence 38.4% to 52.5% | [1][2] | supported | also matches [4] |
| After deletion 28.2% to 42.4% | [1] | supported | |
| Don't -> Do, GPT-5.6-Luna 100% -> 40% | [2] | supported | local adherence, reversed rules |
| No significant adherence difference pass vs fail | [2] | supported | conclusion sentence |
| Paper lists hooks over natural-language rules | [2] | supported | Appendix F heading; [4] says otherwise, contradicted, not used |
| Claude Code hooks = deterministic control, not relying on LLM | [3] | supported | verbatim |
| Caveats: one harness, 100 tasks, 14 rules, smaller models, LLM judge | [2] | supported | "smaller" = Flash-tier, my characterisation |

No unsupported claims kept. Interpretation ("part of obedience is habit", takeaways) is labelled as my reading.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: prose rules vs enforced controls, test rules by removal)
- Writing: pass (hook first, short paragraphs, 5 hashtags, ~2,520 characters)
- Relevance: pass (AI agents, Claude Code, engineering automation)
- Image quality: pass (1920x1080, headline and subtitle fit, 4 chips, footer readable; footer slightly crosses node motif, acceptable). Subtitle rounds 52.5% to 53%.
- Sources: pass (primary paper, official docs, one commentary cross-check)
