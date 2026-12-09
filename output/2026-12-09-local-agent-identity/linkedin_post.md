When a coding agent on a developer laptop calls a company API, the logs usually show one name: the developer who started it.

Microsoft is changing that. Its December 3 security roundup says Microsoft Entra Agent ID (preview) can now be assigned to discovered local agents, starting with GitHub Copilot CLI and Claude Code. Entra already tags agent sign-ins and audit entries as agentic, so the trail can separate the agent from the person who launched it.

Identity is one piece of a wider stack for agents running on endpoints:

• Intune (public preview) uses its app inventory and Agent 365 to discover local agents, and can mark devices running unapproved agents noncompliant for Conditional Access.
• Microsoft Execution Containers (GA on Windows 11) let IT cap an agent's folder and network access, enforced by Windows independently of the agent, starting with Copilot CLI and Codex CLI.
• Defender runtime protection for local AI agents is GA on Windows for supported agents, with Audit or Block mode for malicious instructions and risky actions.
• The Global Secure Access MCP firewall (preview) can allow or block remote MCP servers, tools, resources and prompts.

The caveats matter. The MCP firewall only inspects remote servers over streamable HTTP or SSE, with TLS inspection on. Local stdio MCP servers are invisible to it. The Intune compliance preview matches installed Win32 or Store apps, not npm packages, editor extensions or standalone executables.

Takeaways for engineers:
1. Expect agents to get their own identity. Entra Agent ID supports local agents as OAuth public clients using the authorization code flow with PKCE, with no stored secret.
2. Network controls will miss local tools. Least privilege in the agent's own permission settings still does the heavy lifting.
3. An agent installed with npm or as a bare binary may not show up in inventory, so treat the preview as partial coverage.

Is your team treating coding agents as identities yet, or still as part of the developer's session?

#AIAgents #ClaudeCode #GitHubCopilot #MicrosoftEntra #DevSecOps

Sources:
1. What's new in Microsoft Security, December 2026 (Microsoft Security Blog, 2026-12-03): https://www.microsoft.com/en-us/security/blog/2026/12/03/whats-new-in-microsoft-security-december-2026/
2. A guide to governing local AI agents with Intune (Microsoft Tech Community, 2026-11-17): https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284
3. What's new in Microsoft Entra Agent ID (Microsoft Learn): https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id
4. Agent sign-in and audit logs (Microsoft Learn): https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents
5. Configure the MCP firewall (Microsoft Learn): https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall
