A token budget tells you how much your agent wrote. It does not tell you whether anyone needed it.

On December 3, Google added a Token Misuse detector to Agent Anomaly Detection, the oversight layer for agents on its Gemini Enterprise Agent Platform. It is in Private Preview, on by default for teams that have access, and needs ADK 2.1.0 or later.

The problem is quiet: nothing errors out, so wasteful sessions look like normal traffic. Google names three patterns:

• Token spike: asking for more output than a person could read, like a 30,000-word minimum.
• Recursive meta-summary: each turn reworks the last answer (shrink to one sentence, expand to five, repeat) instead of going back to the source.
• Infinite loop: endless variations, no deliverable.

Detection runs in two stages. A cheap statistical pass screens all traffic, including how token counts grow across LLM calls. Only suspicious sessions are read in full by Gemini, which decides whether it is abuse or heavy honest work. Analysis runs out of band, about two minutes behind the agent, so it adds no latency and never blocks execution. Findings go to Security Command Center with severity, probability, an explanation and fixes.

Google's own numbers come from a seven-hour A/B test on simulated legal document-review traffic: recall on runaway-token abuse rose from 29% to 76%, precision from 94% to 98%, with zero false positives on honest power-user sessions. Google notes it was tuned on document review, so coding or data-pipeline agents may behave differently. Read it as a vendor benchmark.

Takeaways for anyone shipping agents, on any platform:

• Flat per-session token caps punish your best users. Cap what has no value instead: single-turn output length, or follow-up turns that bring no new source material.
• Cost is a security signal. Put token growth per session on the same dashboard as tool misuse and privilege abuse.
• Asynchronous detection needs an enforcement hook. Google's suggestion is an ADK callback that reads findings through the API and stops the session before its next turn.

How are you telling heavy honest use apart from abuse in your agent traffic today?

#AIAgents #LLMOps #AISecurity #GoogleCloud #SoftwareEngineering

Sources:
1. Catch token misuse with Agent Anomaly Detection, Google for Developers Blog, 2026-12-03: https://developers.googleblog.com/catch-token-misuse-with-agent-anomaly-detection/
2. Agent Anomaly Detection overview, Google Cloud docs: https://docs.cloud.google.com/gemini-enterprise-agent-platform/agent-anomalies-overview
3. Agent Anomaly Detection now in Private Preview, Google for Developers Blog, 2026-09-16: https://developers.googleblog.com/agent-anomaly-detection-now-in-private-preview-on-the-gemini-enterprise-agent-platform/
4. Google's Token Misuse detector flags costly AI usage, Help Net Security, 2026-12-07: https://www.helpnetsecurity.com/2026/12/07/google-token-misuse-detector-tool
