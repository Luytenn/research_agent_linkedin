# Research: Kong Konnect MCP server, CVE-2026-13341 (indirect prompt injection via analytics data)

Date (America/Lima): 2026-12-09

## Why this topic
Disclosed publicly on 2026-12-09 (Noma Labs research reported by Infosecurity Magazine and SC Media). Earlier posts covered a web-based indirect prompt injection campaign (2026-12-08) and ClickFix abuse of OpenCode (2026-12-09); this one is distinct: a CVE in an MCP server where attacker-written *telemetry* (User-Agent) reaches the model through a tool, combined with a markdown-image exfiltration channel. Concrete, practical lesson for anyone building or using MCP servers.

## Facts (with source)
- Kong Konnect MCP server (`mcp-konnect`) before 1.0.0 is affected; patched in 1.0.0. [1][2]
- Advisory GHSA-7767-3m3w-2p44 published 2026-05-15; CVSS 3.1 7.4 High, AV:N/AC:L/PR:N/UI:R/S:C/C:H/I:N/A:N. [1][2]
- Mechanism: attacker-controlled request metadata such as the User-Agent is stored in Konnect analytics; MCP server returned it to the assistant without neutralizing; assistant could treat it as instructions or renderable markup; if the client fetches remote resources from model output, sensitive data can go to an attacker URL. [1]
- Related flaw: path manipulation in control plane / group identifiers could make the server call unintended Konnect API endpoints with the user's token. [1]
- Exposure could include secrets returned by other MCP tools, such as plugin configuration, internal hostnames. [1]
- 1.0.0 changes: neutralize untrusted analytics fields; validate control plane/group IDs as UUIDs; encode path segments and query values; raw plugin config output disabled by default (needs tool opt-in and server-side policy opt-in). [1]
- Mitigations: avoid analytics tools against gateways taking untrusted public traffic; keep raw plugin config off; restrict/sandbox agents so tool output can't trigger outbound requests; disable auto-rendering of remote content/links; egress controls; treat analytics-derived text as untrusted. [1]
- Credit: Eli Ainhorn, Noma Security. [1][2]
- CVE published 2026-07-03. [2]
- Repo archived 2026-08-09; deprecation notice points to Kong's hosted Konnect remote MCP server. [5]
- Noma demo: assistant read a gateway credential and embedded it in a markdown image link to an attacker server; named assistants Cursor, Claude Code, Windsurf; some tested models blocked the theft, others allowed it; no in-the-wild exploitation reported. [3 via summaries][4]
- ~74,000 internet-facing Kong deployments counted via Shodan (deployments, not confirmed vulnerable MCP servers). [3 via ZeroHour][4] Not used in the post because it does not measure MCP exposure.

## Contradictions / caveats
- SC Media calls the flaw "critical"; the advisory and CVE rate it 7.4 High. Post uses neither label.
- CWE differs: CVE record CWE-20, GitHub advisory CWE-200. Not used in post.
- Infosecurity Magazine page could not be fetched directly (client error); its claims were read via two independent summaries (SC Media, ZeroHour). Post attributes those claims to Noma "as reported by Infosecurity Magazine".

## Opinions (mine, labelled as such in post)
- The general lesson ("any MCP tool returning logs/tickets/emails returns text strangers wrote") and the "remove one of the three" checklist are editorial, derived from the advisory's mitigations.
