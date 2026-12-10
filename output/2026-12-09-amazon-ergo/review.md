# Review

## Fact-check (fact-checker agent definition, applied in-run)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Launched at AWS re:Invent on December 1 | [1][4][5] | supported | Model card gives 2026-12-01 |
| 1.1T MoE, 55B active, 1M context, 128K output | [1][2] | supported | |
| Text only, always reasons | [1] | supported | |
| Weights on Hugging Face, Amazon Ergo Open-Weights License, commercial use under AUP | [1][2] | supported | |
| Large MaaS providers need separate agreement | [2] | supported | Threshold US$20M; not on model card |
| SGLang and vLLM from day one | [1] | supported | |
| Bedrock $1/M input, $3/M output | [2][3] | supported | |
| 400+ output tok/s on Trainium3 | [2][3] | supported | |
| 14.3 minutes and $1.41 per task, internal eval | [3] | supported | |
| Opus 5.5 better but ~3.5x as long, ~10x cost (per Amazon) | [4] | partially | Secondary, attributed to AWS; worded "Amazon says" |
| Kimi K3.1 Pro TB 4.0 63.3 vs 46.2, DeepSWE 77.9 vs 74.2 | [1] | supported | |
| Trails strongest closed models on first-attempt accuracy; "code that looks right and fails"; let agent test and verify | [1] | supported | |
| MXFP4 checkpoint 626 GB | [1] | supported | |
| Self-hosting: guardrails/data protection on the deployer | [1][2] | supported | |
| All benchmarks vendor-reported | [1][4] | partially | A few model-card cells are independent leaderboard runs, but none of Ergo's own scores; wording kept as "every benchmark here" since all Ergo numbers cited are Amazon's |

Dropped: closed-model internal-eval scores (Opus 5.5 85.3, GPT-6 Astra 80.8), only in secondary sources; overall open-weights ranking claims (sources contradict depending on benchmark set).

## Checklist
- Accuracy: pass. All numbers traced to a source; vendor claims attributed.
- Originality: pass. Own framing (verification loop as the cost lever), not a rewrite of the announcement.
- Writing: pass. Hook first line, short paragraphs, 4 takeaways, question, 5 hashtags, 2,426 characters.
- Relevance: pass. AI agents / engineering automation.
- Image quality: pass. 1920x1080, rendered locally, opened and checked: headline and subtitle fit, chips and footer legible.
- Sources: pass. 3 primary + 1 secondary in post, 1 extra cross-check.
