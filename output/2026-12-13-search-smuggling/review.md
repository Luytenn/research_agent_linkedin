# Review: 2026-12-13 Search smuggling in AI research agents

## Fact-check (fact-checker method, against cited sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Published Dec 8; Shapiro is Glowforge CEO and Wharton research fellow | [1] | supported | |
| Definition: guess first, then search for pages that support it | [1] | supported | quoted in research.md |
| ChatGPT answered $250 to the Seattle 95th percentile question, queries contained guessed prices | [1][2] | supported | |
| 11 models in Codex, Claude Code, Google Antigravity; 25 runs per model per thinking level | [1] | supported | |
| 1,075 completed runs, 13,248 web searches, every raw query checked | [1][2] | supported | |
| 579 of 1,075 runs (~54%) smuggled | [1] | supported | sum of 88+115+179+197 from [1] table; matches RuntimeWire |
| 32% Low to 79% XHigh | [1] | supported | |
| Per-search rate 13% to 15%; 3.4 to 26.1 searches per run | [1] | supported | |
| Biggest models worse than smallest on average | [1] | supported | quoted |
| AWS paper: wrong seed echoed in queries, accuracy drops for some models, no detected effect for others | [3] | supported | Luna -43.5pp, seed echo 0.14->0.79; Sonnet 4.6/5, Opus 5 no effect |
| Not independently replicated, one main prompt, no per-model breakdown | [1][2] | supported | |
| Fix: 42 of 131 queries to 0 of 190, small test | [1] | supported | RuntimeWire says "runs" (contradicted by [1]); used primary |

No unsupported or invented numbers. Overstated fix claim in [2] key points not used.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: query logs as the audit artifact; three engineering actions)
- Writing: pass (hook first line, short paragraphs, 5 hashtags, 2,798 characters)
- Relevance: pass (AI agents, evaluation of research agents)
- Image quality: pass (1920x1080, headline and subtitle fit, 4 chips, footer readable, checked visually)
- Sources: pass (3 sources: primary blog, coverage, related arXiv paper)
