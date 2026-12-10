If five agents share one API key, your MCP server can't tell which one deleted the ticket.

On December 8, Anthropic put workload authorization grants into beta for Claude Managed Agents (by request), and on December 9 added them to self-hosted Managed Agents. The idea: an agent calls an OAuth-protected MCP server as itself, not as you, with no token or secret for you to store or rotate.

How it works. You add a "wag" credential to a vault and get back an issuer URL for your organization. You register that issuer with the MCP server's authorization server and say which agents (or which workspace) may get in. When a session calls the server, Anthropic signs a JWT grant that names the agent, valid for at most 45 seconds, and trades it for an access token using the standard JWT bearer grant (RFC 7523). No refresh token: renewal means a new grant. Agents that share a vault still get separate identities and separate tokens.

The grant format comes from an IETF individual draft edited by Paul Carleton of Anthropic, with co-authors from OpenAI, Okta, Defakto and Ping Identity. Its starting point: every agent of an installation ends up sharing one credential, at the cost of any attribution. It is a draft, not a standard.

It fits agents that act for no single user, like one that triages every new support ticket. For an agent acting for a specific person, the docs still point to that person's token in a vault.

The part to read twice is server side: "If you check only the issuer, every agent in the customer's organization can get access." Match on issuer plus subject, reject "none" and HMAC algorithms, refuse a reused jti, and restrict each token to the requested resource. The self-hosted guide adds: whoever can start or message an agent's sessions uses its access, an MCP server can write a token it receives into a tool result, and a revoked token works until it expires.

Practical takeaways:
- One identity per agent, scoped per server, so your audit log names the agent that acted.
- Short token lifetimes matter, because revocation does not cut off a live token.
- Treat "who can message this agent" as part of its permission set.

How do you attribute actions to individual agents today: separate keys, one service account, or not at all?

#AIAgents #Claude #MCP #OAuth #AppSec

Sources:
1. Claude Platform release notes (Dec 8 and 9, 2026): https://platform.claude.com/docs/en/release-notes/overview
2. Workload authorization grants (Claude docs): https://platform.claude.com/docs/en/managed-agents/workload-authorization-grants
3. Accept workload authorization grants (Claude docs): https://platform.claude.com/docs/en/managed-agents/accept-workload-authorization-grants
4. Workload authorization grants, self-hosted (Claude docs): https://platform.claude.com/docs/en/managed-agents/self-hosted/workload-authorization-grants
5. Workload Authorization Grant, IETF Internet-Draft, rev. 02 (Nov 2026): https://datatracker.ietf.org/doc/draft-carleton-workload-authz-grant/
