# Research: Coding agents over-engineer patches and swallow documented errors (2026-12-09)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Prior items cover agent security, skills evals and
harnesses, not the quality of the patches agents produce. Two arXiv cs.SE papers from Dec 1-2, 2026
give measured, practical guidance for anyone reviewing agent PRs.

## Facts: "Don't Over-Engineer It" (Desai, Wu, Sengamedu; arXiv:2612.04613, v1 2026-12-02; Amazon; AAAI-27 AgenticSE workshop)
- 6,790 agent-task pairs from 14 public agents on SWE-bench Verified.
- Over-engineering = unrequested tests, documentation, refactoring, error handling. Over-Engineering Score (OES)
  compares patch size/location with the reference fix. Per-agent median OES 0.67x to 8.20x.
- Patches at 1-1.5x reference: 59.6% resolved; above 10x: 34.8%. Observational (association, not causal);
  difficulty controls imperfect.
- Intervention (system prompt): "CRITICAL BEHAVIORAL CONSTRAINT: Make the MINIMAL change needed to solve the
  problem. Do not add tests, documentation, type annotations, error handling, or refactoring unless explicitly
  requested. Your patch should modify as few lines as possible while correctly resolving the issue."
- Mean OES -40% (95% bootstrap CI 29-50%) across 14 models from 7 providers; 13 of 14 improved; median per-model -43%;
  -14% excluding test files. Input tokens fell for 13 of 14 models, up to 42%.
- Resolution: no significant aggregate change on any benchmark (pooled +0.6 pp); per-model both directions
  (GPT-5.4 regresses, Sonnet 4.6 improves after multiplicity correction).
- Benchmarks: SWE-bench Verified (500), Multilingual (300), Pro (666 of 731); SWE-agent single model 50.0% -> 62.6%.
- Limits: single run per cell at temperature 0, simplified harness with no shell, OES vs one reference patch.

## Facts: "Green CI, Swallowed Errors" (Chen, Mo, He; arXiv:2612.02421, v1 2026-12-01, v2 2026-12-04)
- Trap: flagged (bare) except in a function whose docstring says the exception must propagate; hidden tests check
  documented behavior. Figure 1: inv_parse_qty wraps int(text) in bare except returning 0; agents narrow to
  except ValueError and keep the fallback; warning clears, CI passes, invalid input still returns 0.
- Real bugs: agents suppressed warnings at most 1.2%. Traps: silenced-not-fixed 22.5% to 75.0% (Study 1).
- Plain CI accepted 85.8% of wrong trap repairs (Study 2, post hoc); with ruff/pylint exception rules 50.0%.
- Mitigations: generic reminder helped 1 of 3 agents; docstring-review turn and docstring-derived CI check helped all 3
  (Study 2). Study 3, real library + recent GitHub functions, 7 agents: swallowed 9.7-51.5% under original CI;
  review turn lowered it for every agent; executable contract witness lowered it for 4 of 5 (covers 50.4% of units),
  12.6-54.8% -> 0.0-6.0% on witnessed units (post hoc).
- Limits: synthetic generator (Studies 1-2), three local models in Study 2, review effect confounded with extra turn,
  minimal four-tool harness, Study 3 amended four times.

## Opinions / interpretation (not facts)
- Daily Eval (2026-12-04): main gain of the minimal prompt is smaller diffs to review, not better fixes.
- Post's own takeaway: review diff size and documented error paths, not just CI status.

## Dropped / not used
- Daily Eval's "held after controlling for task difficulty" framed more strongly than the paper; used the paper's
  observational caveat instead.
- SWE-agent 50.0% -> 62.6% single-model result: not used (one model, could mislead).
