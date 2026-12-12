Your coding agent's log tells you what it meant to do. It is not a record of what ran.

On December 8, Sysdig published a month of data from one software company where a kernel sensor and agent-side hooks recorded the same AI agent sessions. The sensor only observed; it blocked nothing.

What the comparison showed:
• 82% of the time, the agent's own log had no entry when it read a credential file. The kernel logged those reads every time.
• For reads by the agent binary itself (not a shell command it ran), 95% had no agent record.
• The kernel recorded 2.6 million processes against 374,000 logged tool calls, roughly seven processes per call.

Sysdig calls this a limitation, not a flaw. A tool call is the agent's summary of an action, and a file read by the agent's own process is not a tool call. Sysdig's conclusion: agent logs are useful for debugging and resuming sessions, "They're just not reliable audit evidence."

The same gap shows up at the summary layer. In a post published December 10, a security tester described authorised runs of an autonomous security-testing agent (artex-ymh, an older ARTEX fork) against replicas of one customer's eight web apps, and compared its reports with the server logs. Where the agent reported something concrete, the server agreed. But it marked goals done that weren't, and its reports never mentioned 8.1 million requests or a PHP-FPM pool that hit its worker limit 98 times.

The kernel is not complete either: 12% of agent-logged sessions had no kernel record, because MCP, read and edit work spawns no process.

Practical takeaways:
• Keep both layers: the agent log for intent, host telemetry for what actually ran, and correlate them per session
• Enforce credential policy below the agent (the open-source RawTrail, for Claude Code on Apple Silicon Macs, alerts on SSH and cloud key reads and refuses them in protect mode; no independent benchmarks yet)
• Scope agents to short-lived credentials so the reads you miss cost less

Caveats: Sysdig sells runtime security for AI agents, and its data covers one organization for one month.

If an auditor asked what your coding agent touched last week, which record would you hand over?

#AIAgents #AISecurity #ClaudeCode #DevSecOps #Observability

Sources:
1. Sysdig, "What AI agents don't log" (Dec 8, 2026): https://www.sysdig.com/blog/what-ai-agents-dont-log
2. Martin's Blog, "Running ARTEX: What the Agent Reported and What the Server Saw" (Dec 10, 2026): https://mac.sploit.dk/blog/artex-experiments-results-and-target-logs
3. Help Net Security, "RawTrail: Open-source tool records what Claude Code does on a Mac" (Dec 9, 2026): https://www.helpnetsecurity.com/2026/12/09/rawtrail-ai-coding-agent-security
