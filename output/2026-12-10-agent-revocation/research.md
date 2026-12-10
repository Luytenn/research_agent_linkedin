# Research: how fast can you stop a compromised AI agent? (2026-12-10)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Related but distinct: 2026-12-10 workload authorization grants (per-agent OAuth tokens), 2026-12-09 Microsoft Entra Agent ID, 2026-12-08 FBI PSA. This run focuses on revocation speed and the RSA ID IQ Report published 2026-12-07 (new data). Other recent candidates (Android blog Dec 2-9, Claude releases) were already covered.

## Facts (primary sources)
- RSA press release via Business Wire, 2026-12-07 (2027 RSA ID IQ Report: AI Agent Security Risks): 2,551 IT, security, AI, identity and compliance leaders, nine countries.
  - Nearly 80% need more than an hour to stop a compromised agent from acting, or lack the capability.
  - 40.7% say an AI agent already caused a security incident.
  - 53.3% deploy agents faster than they can secure them.
  - 70% of orgs needing over a week to revoke agent access reported an incident vs 22% of those revoking within an hour.
  - Only 33% have more than half their agents tied to an identifiable human owner with lifecycle controls.
  - Incident rate 19% (<100 agents) to 64% (>10,000 agents).
  - Six recommended steps: inventory + owner, scope permissions, named human approval for high-impact actions, fast routine revocation, continuous evidence, close human identity gaps.
- RFC 8693 (IETF, January 2020), Section 2.1: propagating revocation "is not a general property of the STS protocol and would be specific to a particular implementation, token type, or deployment"; an exchange "has no impact on the validity of the subject token or actor token". The `act` claim expresses delegation.

## Opinions and analysis (secondary)
- Techzine (Kim Loohuis, 2026-12-07): correlation between revocation speed and incidents may reflect better-organized security overall, not causation; RSA did not define "AI agent" or "incident"; RSA sells Agent ID products; RSA's Jim Taylor argues for per-action enforcement (AI/MCP gateways) and treating delegations as scoped, time-bound, revocable grants; advises testing what breaks when an agent's access is revoked.
- RSA's Jim Taylor (quoted in release): policy without enforcement "protects nothing".

## Not used
- Methodology details (fieldwork dates, sampling) not published in the release.
- CSO Online/WanAware survey (Aug 2026) looked at as context only; no sample size, so not cited.
- Salesloft/Drift details from Techzine left out (not re-verified against a primary source this run).
