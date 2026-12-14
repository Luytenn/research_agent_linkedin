# Research: UK AISI first technical best practices for frontier AI (2026-12-13, America/Lima)

## Why this topic
Not covered in the last 30 days (memory/topics.md has no AISI entry). Published Dec 10, covered Dec 12-13. Gives engineers a concrete, citable baseline for monitoring agents that run with real credentials, which connects to earlier posts on agent logs and control without repeating them.

## Facts (primary: AISI blog and PDFs)
- Dec 10, 2026: AISI published three documents, each "Version 1.0", "published for discussion", described as voluntary: Monitoring of Frontier AI Systems; Transparency into AI R&D Automation; Risk Documentation of High Stakes Frontier AI Activities. Input welcomed "over the coming months"; no deadline.
- Not a certification; following every practice "may well not be sufficient" (monitoring PDF).
- Monitoring (central claim plus nine claims): unsanctioned activity includes "Disabling or degrading monitoring" and "Tampering with records"; logs to "append-only, tamper-evident storage that monitored AI systems cannot access", "Ideally ... retained for at least a year"; monitoring failures "should never be taken as approval for AI systems to continue running"; synchronous monitoring for critical workloads; "Report recall and false positive rate at the threshold used in deployment"; measure how well AI systems "can persuade or jailbreak AI-based monitors"; CoT monitor "may be combined" with action-only monitor; "Do not assume that human review is the gold standard"; two-person review for high-stakes escalations; search for unlogged inference. Scope excludes external deployment (PPC Land).
- Risk documentation: high-stakes includes training runs expected to advance the frontier, internal deployment "particularly systems that can execute real tool calls", sandbox-escape red-teaming; named senior employee signs off "regardless of risk tier"; review by "a different employee or group"; external review in writing, "advisory", no veto; control incident: "stop the affected agents immediately"; home-government register at least fortnightly, notice within 48 hours of materially undermined assessment.
- R&D automation: capability, compute, data/staffing metrics; share of tasks AI-involved/led/completed; percentage of AI findings humans independently verified; compute AI can allocate without approval; government updates at least fortnightly, public at least monthly.

## Secondary / differences
- Contributor list (Anthropic, Google DeepMind, Meta, OpenAI, METR, Guidelight AI Standards; no endorsement): PPC Land and MLQ.ai give all six; The Decoder names three. Fact-checker could not confirm it in the PDF text it read, so the post attributes it to PPC Land.
- The Decoder: "following them alone isn't enough"; linked to the White House Accord on Super Intelligence.

## Opinion (author's)
Monitoring checklist is a practical baseline for any team running coding/ops agents; no thresholds or enforcement.
