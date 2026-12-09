# Research: FBI PSA on AI-agent-driven attacks (ARTEX)

Date: 2026-12-08 (America/Lima). Category: AI Agents.

## Why this topic
Not covered in the last 30 days (memory/topics.md). The closest prior draft (2026-12-08 indirect prompt
injection campaign) is about attacks on coding agents; this one is about attackers operating agents and
what the FBI tells defenders and agent builders to change. Significant new development: FBI/IC3 PSA dated
2026-12-05, plus a CISA alert the same week.

## Facts (with source)
- FBI/IC3 PSA I-120526-PSA, 05 Dec 2026, "Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector". [1]
- Activity "since at least October 2026" against organizations globally across critical infrastructure sectors "including government and law enforcement". [1][3]
- Agentic tools automate intrusion phases "from reconnaissance through data exfiltration". [1]
- ARTEX: autonomous / AI penetration-testing framework, open source; PSA calls it "one example of a broader shift toward SI-driven, largely automated cyberattacks". [1][2][3]
- Indicators: rapid traffic bursts, rapid API queries, "artex" in User-Agent (e.g. "artex-auth-pentest"), accounts created within seconds; attackers may spoof UA labels like "authorized" or "security-scan". [1][3]
- Mitigations: automate containment (revoke credentials, isolate systems) with post-hoc human review; short-lived, task-scoped tokens instead of permanent machine credentials; internal AI tools processing untrusted external data (emails, invoices, tickets) "architecturally barred from initiating payments, modifying records, or changing system settings without human validation"; rate limits on high-impact APIs, alerts on sequential record lookups; reduce internet-facing surface; Zero Trust access. [1][2][3]
- CISA has "observed and responded to numerous incidents" involving agentic offensive frameworks (AOFs); "AOFs do not change the tactics, techniques, and procedures". [4][2]

## Reported but not used in the post (single secondary source or unverified here)
- 8,427 exposed ARTEX consoles; Storm-0940 / Vapor Panda attributions; European Commission breach (The Hacker News only). [2]
- 102 IP addresses (BleepingComputer). [3]
- NYT report on CIA OSINT network (via Federal News Network, not checked against NYT). [4]

## Opinions
- Elastic's John Harmon: "ARTEX won't be the last tool of its kind." Exabeam's Gabrielle Hempel on automating inefficient SOCs. [4]
- Post's takeaway (agents reading untrusted input should not hold standing credentials or act irreversibly alone) is the author's opinion, grounded in the PSA's recommendations.
