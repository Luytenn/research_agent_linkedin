A User-Agent header was enough to make an AI coding assistant leak a gateway credential.

That is the short version of CVE-2026-13341 in Kong's Konnect MCP server (versions before 1.0.0), found by Eli Ainhorn of Noma Security and disclosed publicly this week.

How the chain worked, per Kong's advisory and Noma's findings as reported by Infosecurity Magazine:
1. An attacker sends ordinary requests to a public gateway, with instructions hidden in the User-Agent.
2. Konnect analytics stores that request metadata.
3. A developer asks their assistant about recent traffic. The MCP server returns the analytics rows without neutralizing them.
4. The model treats the planted text as instructions, reads a credential from gateway configuration, and puts it into a markdown image link. Rendering the image sends the secret to the attacker's server.

The attacker needed no account. The developer only asked a normal question. Noma reported that some tested models blocked the theft and others did not, so model safeguards are not a control you can count on. Noma also reported no exploitation in the wild.

Kong fixed it in 1.0.0 (advisory published May 15, 2026): analytics fields are neutralized before they reach tool output, identifiers are validated as UUIDs, path segments are encoded, and raw plugin configuration output is off by default. The open-source server has since been archived, and Kong points users to its hosted Konnect MCP server.

The lesson is bigger than Kong. Any MCP tool that returns logs, tickets, emails or analytics is returning text that strangers wrote.

What I would check in your own agent setup:
• Treat tool output as untrusted input, not as trusted context.
• Don't let one session combine untrusted data, access to secrets, and an outbound channel. Remove one of the three.
• Turn off auto-rendering of remote images and links where you can, and put egress controls on agent runtimes.
• Make tools that return secrets opt-in, as Kong now does.

Which of your MCP servers hand the model text written by people you don't know?

#AIAgents #MCP #PromptInjection #AppSec #DevSecOps

Sources:
1. Kong, "Stored Prompt Injection and Credential Exposure via Untrusted Analytics Data in Kong Konnect MCP" (GHSA-7767-3m3w-2p44): https://github.com/Kong/mcp-konnect/security/advisories/GHSA-7767-3m3w-2p44
2. CVE-2026-13341 record: https://www.cve.org/CVERecord?id=CVE-2026-13341
3. Infosecurity Magazine, "Kong MCP Flaw Let Attackers Steal Secrets via AI Coding Tools": https://www.infosecurity-magazine.com/news/kong-mcp-flaw-ai-coding-secrets/
4. SC Media, "Security flaw in Kong Model Context Protocol server exposes AI coding assistants": https://www.scworld.com/brief/security-flaw-in-kong-model-context-protocol-server-exposes-ai-coding-assistants
