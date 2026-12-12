# Research: Agent logs are not audit evidence (2026-12-12)

## Why this topic
Not covered in the last 30 days (memory/topics.md has no Sysdig, agent logging or host telemetry entry). Closest past topics: RSA agent revocation (Dec 10) and Actions log secret scanning (Dec 11), which are different angles.

## Facts
### Sysdig, "What AI agents don't log" (Crystal Morin, Dec 8, 2026)
- One software development organization, one month; kernel sensor plus agent-side hooks recorded employees' agent sessions; the sensor collected and did not enforce.
- "Eighty-two percent of the time, the agent's own log had no entry when it read a credential file." The kernel logged those reads every time.
- Reads by the agent binary itself (not a shell command it ran): "Ninety-five percent of those reads had no agent record."
- Kernel: 2.6 million processes vs 374,000 tool calls in agent logs, roughly seven processes per reported tool call (6 to 9 per logged shell call).
- Kernel gaps: 20% of kernel-captured sessions had no tool call in the agent log; 12% of agent-logged sessions had no kernel record (MCP, read, edit sessions spawn no process).
- Framed as "not a flaw, per se. But it is a limitation." Agent logs good for debugging and session resumption: "They're just not reliable audit evidence."
- Four records to validate an agent action: intent, agent log, what actually ran, what the agent could reach.
- Recommendations: log at agent and kernel, correlate, enforce at the kernel, scoped short-lived credentials.

### Martin's Blog, "Running ARTEX: What the Agent Reported and What the Server Saw" (Dec 10, 2026)
- Authorised runs of artex-ymh (older ARTEX fork), glm-5.3 planner, against Metasploitable/DVWA controls and replicas of one customer's eight web apps (no production data). Tests ran Nov 18 to Dec 6.
- "Where ARTEX reports something concrete, the server agrees with it." Disagreements in the summary layer.
- task-2 and task-5 marked Done though goals were not met as written (false completions).
- 8,161,553 requests not shown as a number in the result view; PHP-FPM hit worker limit 98 times (84 + 14); availability not mentioned.

### Help Net Security, "RawTrail" (Mirko Zorz, Dec 9, 2026)
- Open-source macOS tool, Apple Silicon, macOS 26+, Endpoint Security entitlement; records processes, file changes, network activity tied to the Claude Code session, plus prompts and tool calls from transcripts.
- Alerts when a session opens SSH keys or cloud credentials with a program other than the file's own tool; in protect mode refuses the read.
- "there are no independent numbers yet"; 23 attack scenarios are the author's own.

## Opinions / interpretation (ours)
- Agent log = intent; host telemetry = what ran; correlate per session.
- Short-lived credentials limit the cost of reads you miss (own advice, consistent with Sysdig).

## Caveats
- Sysdig is a vendor of runtime security for AI agents; single organization, one month; agents not named.
- ARTEX post is one tester's lab study; RawTrail has no independent benchmarks.
