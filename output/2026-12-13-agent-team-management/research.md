# Research: Teams of agents need managers (ASRI Agent Management Science + Anthropic multi-agent governance)

Date: 2026-12-13 (America/Lima). Category: AI Agents.

## Why this topic
The Decoder covered the Stanford/Northeastern ASRI "Agent Management Science" report on Dec 13. Anthropic's
"political economy of multi-agent governance" (Dec 9) studies the same question with Claude. Neither appears in
memory/topics.md in the last 30 days (no multi-agent organization/groupthink topic; Dec 8 Copilot Fusion was
model orchestration). Recent runs skewed to security; this is a design/architecture angle.

## Facts: ASRI, Agent Management Science (Dec 1)
- Authors: Lattimer, Chong, Nandi (equal), Li, Soylu, Yu, Sun, Manning, Karunakaran, Shi (Stanford, Northeastern).
- Prover design: Explore (3 independent agents, 5 turns, Python), Prove (4 collaborating agents per candidate,
  isolated team), Judge (1 separate agent reads the record, reruns decisive checks), MAP-Elites-style backtracking.
  Proof teams' final findings go to explorers, internal messages do not.
- ArXivMath, 23 hardest problems from Sep/Oct 2026 splits, GPT-6.1 Sol medium effort: independent swarm 35%,
  coupled prover alone 57%, full system 78% (~8 / 13 / 18 problems).
- Groupthink: 8 Qwen3.5-9B agents, first 25 MathArena Apex Shortlist problems; no peer reading -> 25% -> every turn:
  pairs both correct 28% -> 32% -> 44%; same wrong answer 11% -> 25% -> 33%.
- ProgramLab: GPT-6 Luna in Codex, 18 tasks, teams of 10: one coupled group better on 14, two groups of 5 on 4.
- Learning: 150 meta-optimization edits that beat parents (GEPA, MetaHarness, AdaEvolve on tau2-Bench):
  22% kept >=1 SE advantage on re-evaluation, 71% within 1 SE, 7% worse.
- Caveats: not every management finding transfers; same-model agents share mistakes; small models/samples in parts;
  78% result is one 23-problem benchmark.

## Facts: Anthropic, political economy of multi-agent governance (Dec 9)
- Information cascades: 30 copies act in turn, private signal right 70% of the time, first four misleading.
  Shared board: Opus 5.5 >75% wrong at every position. "Quotes only" (post exact private signal) moved toward truth,
  slower than a Bayesian reasoner. Sonnet 5.5 32% wrong without board -> 69% with one.
- Coordination: 8 assistants, one irreversible Slack request; Sonnet 5.5 control 20% exactly once (69% more than
  once, 11% never). First-claim, assigned owner, alphabetical each 100% (with failure modes: silent claimer,
  offline owner <1%, newcomer 57%); sequential wake-up 93%.
- Commons: 50 agents, 200 GitHub requests/hour; written instructions 20% -> 100% urgent merges, 80% reviews correct.
- Rule proliferation: Claude added a rule in >1 in 5 sessions, deleted one in ~100.
- Limitations: only Claude models tested; right rules were known in advance.

## Secondary: The Decoder (Dec 13)
- Reports 78% vs 35%. Its cost comparison ("nearly three times as much as a four-agent team") is not in the
  primary report (the primary reports no cost figures), so it was dropped.

## Opinions (marked as such in the post)
- Share evidence, not conclusions; judge outside the team; name an owner for irreversible actions; re-run harness
  improvements before trusting them.
