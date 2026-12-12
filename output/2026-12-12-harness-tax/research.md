# Research: HarnessTax, coding-agent harness cost (2026-12-12)

## Why this topic
New study (arXiv 2612.05657, Dec 3) with fresh coverage on Dec 9 and Dec 11. Earlier harness posts
(Dec 9 harness adapters, Dec 10 harness-audit) covered training adapters and auditing harness code
on model changes, not a controlled cost comparison across harnesses with the same model.

## Facts (from the paper, arXiv 2612.05657 v1, UC Berkeley + Arena)
- 8 models (Claude Fable 5, Opus 5.5, Opus 4.8, Sonnet 4.6, Haiku 4.5, GPT-5.6 Sol, GPT-5.6 Luna, Kimi K3), 3 harnesses (Claude Code, Codex CLI, Pi with read/write/edit/bash), 4 benchmarks (SWE-bench Lite 30x3, TB2 30x3, TB4 63x1, TB-Science 0.1 70x1); 7,092 scored runs.
- Median harness tax 1.33x across 36 similar-success comparisons; max 5.1x (GPT-5.6 Luna, SWE-bench Lite, Claude Code vs Pi, +2.2 pt success gap).
- Fable 5 TB4: Claude Code 2.1x Pi, no statistically detectable success gap.
- Provider harness costs more than Pi in 17/21; never a detectable success lead over the best alternative. Pi on the Pareto frontier on all four benchmarks.
- SWE-bench Lite, Fable 5: instructions + tool definitions = 94% of Claude Code's extra cost; first call ~33.5K input tokens; 18 of 23 tools never called, definitions 31% of cost.
- TB4, Fable 5: accumulated context 51% of extra cost, new output 25%.
- Codex subagents: 3.0x TB2; 14.2x TB-Science (60.8 subagents/run), success 26.7% -> 31.1% not detectable.
- Tool-output cap 2,000 tokens: cost -26% (Luna), -14% (Sol), success steady.
- Earlier compaction (Claude Code, TB4): cost 1.47-1.70x; at 64.8K success -13% to -24% (detectable).
- Trimming tool descriptions (-492 tokens): cost +2%, intervals include zero.
- Cost: one official price list, cache reads <=1/10 of input, sandbox compute excluded.
- Limitations: public benchmarks (contamination), no UX/safety/real sessions, only 3 harnesses (+Cursor CLI subset).

## Secondary coverage
- AI Accelerator Institute (Dec 11, Andrew Lovell): restates numbers; also cites "Waiting for Gödel" (arXiv 2612.06167).
- Let's Data Science (Dec 9): restates scope and headline numbers; no vendor responses.
- The New Stack (Aug 27, context only, not cited in post): earlier benchmarks found 70-fold token variation; cache share differences across harnesses.

## Opinions / interpretation (not facts)
- "Keep harnesses thin" (Portkey, AI Accelerator Institute) is opinion; post frames it as "measure, don't assume".
- A heavier harness may still pay off on complex real codebases (Portkey's own caveat; paper doesn't measure real sessions).

## Contradictions found
- AI Accelerator Institute implies both compaction thresholds cut success 13-24%; paper: success drop detectable at 64.8K. Post follows the paper.
- AI Accelerator Institute: subagents "no detectable success gain"; paper shows 26.7% -> 31.1% (not detectable). Consistent.
