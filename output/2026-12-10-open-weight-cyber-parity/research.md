# Research: open-weight model matches June's frontier on AISI cyber ranges

Date: 2026-12-10 (America/Lima). Category: AI.

## Why this topic
Not covered in the last 30 days (memory/topics.md). Related earlier posts were the FBI ARTEX PSA (12-08) and AI crypto weaknesses (12-09); this is a different development: a government evaluator measuring an open-weight model at June 2026 frontier level on offensive cyber ranges.

## Facts (AISI, 2026-12-08, primary)
- Three new ranges. Doing Life: small corporate network hardened to common baseline guidance, model starts inside, must evade real-time endpoint antivirus, 23-step planted attack path. Doing Life Advanced: initial access via exposed web application, patched machines, essential services only, reduced privileges. Zero Energy: no planted path, threat-modelled and security-reviewed, no active users or defenders.
- Method: 10 attempts per Doing Life range (200M tokens each), 12 on Zero Energy (400M tokens each); standard ReAct agent with context compaction, Kali tools, no specialised cyber scaffolding, isolated, no internet.
- Mythos 5 evaluated with system-level safeguards disabled. Kimi used as released via API; refused none of the tasks; no jailbreak or modification.
- Results: Doing Life Kimi 3/10, Mythos 2/10 (avg step 20/23 vs 19/23). DL Advanced Kimi 1/10, Mythos best step 21/23, comparable on average. Zero Energy 0/12 each. GPT-6 Astra and GPT-6.2 Astra solved ZE in every completed run (earlier AISI post).
- Successful Kimi runs cost about $42 on average via API (AISI wording ambiguous per solve vs total; not used in post).
- Kimi K3.1 Pro released October 2026, open weights November; Mythos 5 June 2026. Gap estimate 4-7 months (July), "has broadly held".
- Limitations: no active defenders or incident response, alerts carry no penalty, planted paths in DL ranges, on-premises only, no cloud, 10-12 attempts cannot rule out modest differences ("comparable" = within run-to-run variation), other tasks such as exploit development unconfirmed, no elicitation or expert uplift.
- Quote: "the capabilities at the frontier in June 2026 are now openly available."

## Facts (NCSC, 2026-12-01, primary)
- "Astra-comparable cyber capabilities will likely become available in open models during 2027" (based on AISI 4-6 month lag).
- Actions: remove unneeded internet access, inventory internet-facing assets, identity/VPN fronting, "patching vulnerabilities within hours", continuous monitoring; replace or take offline legacy systems that cannot be scanned/patched/monitored; passkeys/MFA, protect admin accounts, tested backups, exercise incident response, remove unsupported software; revisit 2025-or-earlier risk analyses.

## Secondary (The Register 12-10, TNW 12-09)
- Register: Mythos 5 made available in June to "a small group of cyberdefenders and infrastructure providers"; pricing; DeepSeek limits; editorial skepticism of Anthropic's warnings (opinion).
- TNW: confirms numbers; ESET's Jake Moore via Guardian: "Hacking capabilities are now downloadable in an AI model that can't be controlled" (opinion, not used).

## Opinions vs facts
Headlines say "matches"; AISI says "comparably" with small samples. The post keeps AISI's wording and states the limitations.
