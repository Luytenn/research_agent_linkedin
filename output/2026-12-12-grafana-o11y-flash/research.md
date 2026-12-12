# Research: Grafana O11y-1 Flash and Gavel-1 (2026-12-12)

## Why this topic
Released Dec 10, 2026; not covered in memory/topics.md. Engineering-automation angle (open-weight specialist model for an agent working over MCP, plus a judge model for agent outcomes). Related but distinct from the 2026-12-10 "decision models as tool-call guards" post (that was pre-action guarding; Gavel-1 is post-hoc outcome verdicts), so Gavel-1 is kept secondary.

## Facts (sourced)
- O11y-1 Flash: LoRA fine-tune of Qwen3.8-27B; Apache 2.0; BF16 and FP8 on Hugging Face (S1, S2).
- Training data: 11,976 agent-turn examples from Grafana Assistant sessions on internal evaluation tasks; synthetic; no customer data or support tickets (S1 FAQ, S2).
- Works with the open source Grafana MCP server; tailored to LGTM (Loki, Grafana, Tempo, Mimir); needs an MCP-capable agent runtime (S1).
- o11y-bench 1.1 (64 tasks, three attempts): 52/64 (81.3%) vs 41/64 (64.1%) best Qwen3.8-27B leaderboard result (S1, S2). Dashboarding 1/7 -> 4/7. IFBench 79 vs 79.5, HLE 30.2 vs 30.8, within noise (S1). Benchmark excluded from training (S1). FP8 not fully benchmarked (S1).
- The New Stack: Claude Opus 5.5 solved 60/64 on the same leaderboard (S4).
- Stated limits: some tasks regressed; limited task set; base and fine-tune served by different providers; may generate incorrect queries, misinterpret telemetry or reach unsupported conclusions; start with a narrowly scoped service account (S1).
- Gavel-1: decision models reading agent conversations, returning fail/partial/pass probabilities (S2, S3). Gavel-1 (from Decider 1.3) private preview in Grafana Cloud; Gavel-1 Flash (5B) and Nano (2B) open weight, Apache 2.0 (S3).
- JudgeBench (internal, 538 sessions, 94 tasks): Gavel-1 88.2 vs Haiku 5.5 66.0; Decider 1.3 base 73.8 (S3). About a quarter of Haiku's cost per early internal testing (S3). 1.1 s vs 4.5 s per session (S3, S2).
- Nano "not yet reliable as a pass or fail decision model: it passes 45% of bad sessions"; probabilities "aren't perfectly calibrated"; choose thresholds on your own labelled sessions (S3).

## Opinions / interpretation
- Porter (S4): "start with the evaluation, not the model." Post takeaways (eval first, narrow specialist, judge as signal, permissions still matter) are the author's framing.

## Contradictions noted
- S1 FAQ says the model "was built from scratch", contradicting its own LoRA fine-tune description; post follows body text, S2 and S4.
- Gavel-1 latency: S4 says ~0.4 s; S2/S3 say ~1.1 s. Not used in the post.
- S2 calls the 66 score "the previous decision model"; S3 names it Haiku 5.5. Post uses S3.
- Pass^3 described as "all three attempts" (S1, S2) vs "average score across three runs" (o11y-bench 1.1 post). Post uses the release wording.
- All benchmarks are Grafana's own; no independent reproduction.
