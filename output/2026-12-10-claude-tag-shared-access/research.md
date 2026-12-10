# Research: Claude Tag GA in Slack and its shared-access model (2026-12-10)

## Why this topic
Claude Tag went GA on 2026-12-08 and is not in memory/topics.md. Related but distinct from earlier posts on
Gemini team minis (agent mailbox identity) and workload authorization grants (per-agent OAuth tokens): this one is
about shared channel credentials, where every channel member inherits whatever the agent's connector can do.
Rejected candidates: Android large-build guidance and ML Kit Decisions (already in progress or drafted elsewhere in
the project), OpenAI Codex NemesIIS disclosure (OpenAI post not read directly), Proton Lumo Code (secondary only).

## Facts (sourced)
- GA in Slack 2026-12-08, Team and Enterprise plans; beta since June 2026 (1, 2, 5).
- Tag @Claude in a thread; it posts a checklist, works in a sandbox, reports in the thread (2, 4).
- Anthropic: 20,000+ organizations in 100+ countries use it weekly (1; vendor-reported, repeated by 5).
- Not available with ZDR, CMEK or the HIPAA configuration; no data residency; not covered by the BAA (1, 3, 5).
- In channels Claude acts under its own service accounts: Claude app (Slack), Claude GitHub App, a service account per other tool (3, 4).
- "Anyone in one of those channels can ask Claude to act with the credential, so whatever the connected account can read or write is available to every member of those channels." (3)
- By default anyone in the paired workspace can invoke Claude, with or without a Claude account; Owner can restrict (Team: org members; Enterprise: roles) (1, 3).
- "The first credential you add for a service on the Connectors tab applies in all of Slack as soon as you save it." (1, 3)
- "Access on a public channel reaches anyone who joins." (3)
- "Isolating a credential doesn't isolate what Claude knows": workspace notes from public channels are read in every channel of the workspace; public channels searchable by keyword (3).
- Credentials kept in a credential store, injected at Agent Proxy; model and sandbox not given the key; egress default-deny apart from GitHub (separate proxy); new environments default to Limited access (package registries, developer hosts) (3, 4).
- Personal connectors: used only for the owner's own tasks after approval, recorded under their name (3, 4).
- Slack Connect: off until an admin enables it; channel-attached bundles apply, including those attached before sharing; check the access table first (1, 3).
- Recommendation in docs: dedicated identity per service, not a personal login (3).

## Opinions / analysis
- Unite.AI: adoption depends as much on compliance setup as on connectors (opinion).
- Own framing: connector scope is the real permission boundary; strong credential isolation does not limit an overly broad grant.

## Caveats
- Docs pages read were stored copies from 2026-10-26 carrying a public-beta banner. Key defaults (who can tag, first credential applies to all of Slack, sandbox, service accounts) are repeated in the GA blog of 2026-12-08.
