# Research: 2026-12-12 Test the grader before the score (RSI-Exam 1.0 + Amazon AutomationBench audit)

## Why this topic
Not covered in the last 30 days (memory/topics.md has harness cost (HarnessTax) and eval-awareness, but not grader validity or visible-vs-hidden generalization). Two independent reports landed Dec 8 and Dec 10 with the same lesson for anyone running agent evals.

## Facts (from primary sources)
### RSI-Exam 1.0 (arXiv 2612.12838 v1, Dec 8, 2026; preprint)
- 80 research tasks, six domains (35 public, 45 private per README); tasks from 130+ experts at 50 institutions.
- Agent has up to 12 hours to improve a working method, self-checking on visible inputs only; verifier runs the submitted method on hidden inputs and never returns the score.
- Scale: starter 0, reference 60, justified ceiling 100.
- 19 model-harness systems, 1,520 rollouts.
- Every system scores lower on hidden inputs; relative decrease 8.1% (Claude Opus 5.5) to 20.4% (Hy4 preview), mean 14.2%.
- Strongest: GPT-6.2 Astra with Codex, mean 48.7/100.
- Continuation from strongest submission: strongest system improves on 55% of tasks, weaker system 5%.
- Stronger systems more often verify a gain on their own held-out evaluation before accepting it; step count and run time not the main factors.

### Amazon Science, "Shoring up the AutomationBench benchmark" (Chen Liu, Dec 10, 2026)
- About 40% of AutomationBench's 600 public tasks contain defects (mainly verifiers and instructions).
- 32,000+ clean rollouts, three models, two harnesses.
- 64 always pass, 371 intermittent, 165 never pass; 118 of 165 stall at partial credit >= 0.7.
- 78-task validation sample: "29 of 78 reject correct solutions and 20 accept wrong ones."
- Six bugs in shared text-matching code affect 26 tasks.
- One model: 40.7% (Codex CLI scaffold), 30.0% (official harness, same tasks), 13.24% (private leaderboard).
- "A score without its scaffold is not a measurement."

### Zapier, "Introducing AutomationBench" (Apr 20, 2026)
- Deterministic end-state grading, no LLM-as-judge; public set plus private set for verified provider evaluation.

## Opinions / interpretation
- My framing: eval results measure the grader and harness as much as the agent; hold out a split, test the grader with known-good/known-bad answers, report harness with score.
- AutomationBench audit is Amazon's own; no Zapier response found as of Dec 12.
