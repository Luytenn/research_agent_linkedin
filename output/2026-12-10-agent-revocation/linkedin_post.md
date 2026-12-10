How long would it take your team to stop a compromised AI agent? For nearly 80% of organizations in a new RSA survey, the answer is more than an hour, or never.

RSA's ID IQ Report, released December 7, surveyed 2,551 IT, security, AI, identity and compliance leaders in nine countries. 40.7% said an AI agent had already caused a security incident. 53.3% said they deploy agents faster than they can secure them. Only 33% have more than half their agents tied to an identifiable human owner.

The number I keep coming back to: 70% of organizations that need over a week to revoke an agent's access reported an incident, versus 22% of those that can revoke within an hour.

Read that with care. It is a vendor survey, RSA sells agent identity products, and respondents were not given a definition of "AI agent" or "incident". As Techzine points out, fast revocation may simply mark teams with better security overall. Correlation, not proof.

Still, the engineering lesson holds. A kill switch you have never tested is a hope, not a control.

Delegation makes it harder. OAuth 2.0 Token Exchange (RFC 8693), a common way to hand an agent a narrower token, says propagating revocation is "specific to a particular implementation". Revoking the original token does not, by the standard alone, kill the tokens derived from it.

What I would do this sprint:
- Give every agent its own identity and a named human owner. No shared service accounts.
- Prefer short-lived, task-scoped tokens, so expiry is your backstop when revocation misses.
- Check per action at a gateway, not only at login, and send high-impact actions to a human.
- Run a revocation drill: cut one agent off, time it, and record which jobs break.

When did your team last rehearse turning an agent off?

#AIAgents #AgentSecurity #IdentitySecurity #OAuth #SoftwareEngineering

Sources:
1. RSA Research: Nearly 80% of Organizations Need More than an Hour to Stop a Compromised Agent (RSA via Business Wire, 2026-12-07): https://via.tt.se/pressmeddelande/4676673/rsa-research-nearly-80percent-of-organizations-need-more-than-an-hour-to-stop-a-compromised-agent?publisherId=259167
2. Companies struggle to safely disable AI agents (Techzine, 2026-12-07): https://www.techzine.eu/news/security/146285/companies-struggle-to-safely-disable-ai-agents/
3. RFC 8693: OAuth 2.0 Token Exchange (IETF, January 2020): https://www.rfc-editor.org/rfc/rfc8693
