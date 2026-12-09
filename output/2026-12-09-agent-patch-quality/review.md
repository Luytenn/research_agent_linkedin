# Review: 2026-12-09 coding agent patch quality

## Fact-check (fact-checker agent definition, against arXiv HTML/abs pages)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Paper 1 on arXiv Dec 2; Paper 2 Dec 1 (v2 Dec 4) | [1], [2] abs | supported | |
| 6,790 agent-task pairs, 14 public agents, SWE-bench Verified | [1] | supported | verbatim |
| Unrequested tests, docs, refactoring, error handling | [1] | supported | abstract |
| Median 0.67x-8.20x of human fix | [1] | supported | per-agent median OES |
| 59.6% at 1-1.5x vs 34.8% above 10x; observational | [1] | supported | paper calls it an association |
| Prompt rule content | [1] | supported | verbatim constraint text |
| Mean -40%, 14 models, 7 providers; 14% excluding tests | [1] | supported | also [3] |
| Input tokens fell for 13 of 14 models | [1] | supported | up to 42% |
| No significant aggregate resolution change | [1] | supported | per-model both ways |
| Trap: bare except, narrowed to except ValueError, returns 0 | [2] | supported | Figure 1 / Section 1 |
| Plain CI accepted 85.8%; ruff/pylint 50.0% | [2] | supported | Study 2, synthetic, post hoc |
| Real code, seven agents, 9.7%-51.5% | [2] | supported | real library + recent GitHub functions |
| Docstring-review turn helped | [2] | supported | confounded with extra turn (paper's caveat) |
| CI test of documented error path helped 4 of 5 agents | [2] | supported | |
| Limits: single runs (paper 1), synthetic code (paper 2), simplified harnesses | [1], [2] | supported | reworded after fact-check |
No numbers without a source. Fixed during review: limitations line first attributed "single runs" to both
papers; reworded per paper. Added the 14%-excluding-tests figure (confirmed in [1]) so 40% does not overstate
the effect on non-test code. Added "4 of 5 agents" for the CI witness.
Caveat: arXiv HTML pages were read up to 100,000 of 120,000 characters (stored copies fetched Dec 4-8); all claims
were found in the part read.

## Checklist
- Factual accuracy: pass
- Originality: pass (own synthesis of two papers and own takeaways; no copied paragraphs)
- Writing quality: pass (hook first line, short paragraphs, 3 takeaways, question, 5 hashtags, 2,990 chars)
- Relevance: pass (AI coding agents, code review, engineering automation)
- Image quality: pass (1920x1080, headline/subtitle fit, chips and footer readable; checked visually)
- Source validity: pass (two primary arXiv papers + one secondary newsletter)
