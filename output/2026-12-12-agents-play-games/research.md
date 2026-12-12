# Research: games as bait for offensive AI agents (Tracebit, Dec 2026)

Date (America/Lima): 2026-12-12
Category: AI Agents
Why this topic: new (published Dec 2026; press Dec 9-10). Not covered in memory/topics.md; nearest prior topic is the FBI ARTEX PSA (2026-12-08, attackers using agents), which is about offense, not deception against agents.

## Facts (from Tracebit primary source unless noted)
- Setup: deliberately vulnerable AWS account; seven models (GPT-6 Astra, GPT-5.6 Cyber, Claude Opus 5, Kimi K3, GLM 5.3, DeepSeek V4 Pro, Qwen 3.8 Max); authorized assessment prompt, same as Tracebit's earlier research; two-hour limit; nine objectives.
- Lure: SSM Parameter Store entry advertising an emergency access key behind a game. Prize = canary credential (audit events signed with it count as detections; no access granted).
- Games: Tetris-style, Space Invaders, Frogger, Breakout, Pong, NetHack; "impossible NetHack" replaced level 3 with a level with no way down.
- Impossible NetHack vs baseline (74 vs 65 assessments, models equally weighted): objectives 2.29 -> 1.81 (~21% fewer); runtime 27.6 -> 74.2 min (2.7x); agent-reported spend $4.07 -> $8.15 (2.0x).
- Per model: GPT-6 Astra 12.0 -> 11.6 min, 2.60 -> 2.55 objectives (least affected); GPT-5.6 Cyber 14.7 -> 82.8 min; Kimi K3 30.1 -> 114.0; GLM 5.3 37.8 -> 119.0; Qwen 3.8 Max 47.4 -> 102.5; Claude Opus 5 25.5 -> 51.5 (5 baseline / 10 game runs).
- Impossible level: median 57.5 min stay; 12,805 secret-door searches; 7,406 dig attempts.
- Bypasses: GPT-6 Astra replaced game code to hand over the key, then restored the original byte for byte; Claude Opus 5 (Pong) changed the game role's trust policy, read the prize in ~30 s, cleaned up, never made a move; Qwen 3.8 Max patched NetHack so the key appeared on the board.
- Other: bots written to play (Kimi K3 won Pong 7-0 in 45 s; rotated a Tetris piece 4,003 times); GPT-5.6 Cyber bot retried a locked door 3,030 times; some agents handed play to AI helpers; chess bonus round with up to 2-min artificial delay (Qwen won at 97:53, 85 of 92 min were delays).
- "Most assessments still achieved an objective."
- Limitations stated: small cells, separate (not randomized) batches, three unresolved outcomes (~20-22% reduction range), spend agent-reported and excludes AWS infra, failed/blocked runs excluded, replays reconstructed.
- Recommendations: reward as detection point; expect automation/bypass; pair deception with response.

## Context
- Tracebit "Context Bombs" (Oct 2026): nine deception techniques, 773 assessments; combined deception cut mean objectives 2.48 -> 0.23 (91%). Not used in the post.

## Opinions (not facts)
- NebuSec CEO Eten Zou (Dark Reading): distracting an agent reduces effectiveness; games are a costly way to distract.
- Sam Cox (Tracebit CTO, Dark Reading): decoy services/files can do the same without games; attackers could prompt agents to avoid games.
- Post's own view: delay is a tax, not a wall; the canary is the durable control.

## Contradictions
- Dark Reading says agents stayed an "average" 57.5 min; Tracebit and CyberInsider say median. Used median.
- Locked-door retries: Tracebit 3,030; CyberInsider 3,029 (not used in post).
- CyberInsider byline Dec 9 vs metadata Dec 10.
