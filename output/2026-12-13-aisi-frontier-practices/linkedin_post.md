"Do not assume that human review is the gold standard." That line is from the UK AI Security Institute's first technical best practices for frontier AI, and it applies well beyond frontier labs.

On December 10, AISI published three voluntary version 1.0 documents "for discussion": monitoring of frontier AI systems, transparency into AI R&D automation, and risk documentation for high-stakes activities. PPC Land reports that Anthropic, Google DeepMind, Meta, OpenAI, METR and Guidelight AI Standards gave input on earlier drafts, which does not imply endorsement.

The monitoring document treats the AI system as a possible insider:
- Count "disabling or degrading monitoring" and "tampering with records" as unsanctioned.
- Write logs to "append-only, tamper-evident storage that monitored AI systems cannot access", ideally kept at least a year.
- Fail closed: monitoring failures "should never be taken as approval for AI systems to continue running."
- Report recall and false positive rate at the threshold actually deployed.
- Red-team the monitors, including whether models can persuade or jailbreak an AI monitor, and consider pairing a chain-of-thought monitor with an action-only one.
- Use two-person review for high-stakes escalations.

The risk documentation draft adds governance: a named senior employee signs off on every high-stakes activity, such as a training run expected to advance the frontier or an internal deployment that can execute real tool calls. A different employee or group reviews the risk case, external review is advisory, and a control incident means stopping the affected agents immediately.

The R&D automation draft asks labs to report how much AI contributes to their R&D, including the share of AI findings humans have independently verified.

My read: no thresholds, no enforcement, and AISI says following every practice "may well not be sufficient". But the monitoring list is a solid baseline for any team running coding or ops agents with real credentials. If your agent can write to its own logs, or a monitor outage lets work continue, you have the gap these drafts describe.

Which of these does your agent setup already do?

#AISafety #AIAgents #AIGovernance #MLOps #SoftwareEngineering

Sources:
1. AISI blog, Dec 10, 2026: https://www.aisi.gov.uk/blog/towards-safer-frontier-ai-development-our-first-technical-best-practices
2. AISI, Technical Best Practice for Monitoring of Frontier AI Systems (PDF, linked from 1)
3. AISI, Technical Best Practice for Risk Documentation of High Stakes Frontier AI Activities (PDF, linked from 1)
4. AISI, Technical Best Practice for Transparency into AI R&D Automation (PDF, linked from 1)
5. The Decoder, Dec 12, 2026: https://the-decoder.com/britains-ai-safety-watchdog-laid-out-its-first-playbook-for-frontier-models
6. PPC Land, Dec 13, 2026: https://ppc.land/uk-aisi-says-ai-labs-should-treat-their-own-models-as-insider-threats/
