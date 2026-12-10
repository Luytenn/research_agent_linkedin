# Review

## Fact-check (fact-checker agent definition, applied in-run)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| CVE-2026-13341, Kong Konnect MCP server before 1.0.0 | [1][2] | supported | |
| Found by Eli Ainhorn of Noma Security | [1][2] | supported | |
| Disclosed publicly this week | [3][4] | supported | Both dated 2026-12-09 (CVE itself published July) |
| Instructions hidden in User-Agent, stored in Konnect analytics | [1][4] | supported | |
| MCP server returned rows without neutralizing them | [1] | supported | |
| Model reads credential from gateway config, puts it in markdown image link, rendering sends it out | [1][4] | supported | Advisory describes generically; SC/Infosecurity describe the demo |
| Attacker needed no account | [2] | supported | CVSS PR:N; UI:R (developer's question) |
| Some tested models blocked it, others did not | [3 via summaries][4] | supported | SC: safeguards "inconsistent" |
| No exploitation in the wild reported | [3 via ZeroHour] | partially | Only secondary summary; worded as "Noma also reported" |
| Fixed in 1.0.0, advisory published May 15, 2026 | [1] | supported | |
| 1.0.0 changes (neutralize, UUIDs, encoding, raw plugin config off) | [1] | supported | |
| Server archived, Kong points to hosted Konnect MCP | [5] | supported | |
| Mitigation bullets | [1] | supported | Framing is editorial |

Dropped: "critical" label (contradicts CVSS 7.4 High); 74,000 deployments figure (measures Kong deployments, not vulnerable MCP servers); named list of affected assistants (secondary only; post says "an AI coding assistant").

| Check | Result | Notes |
|-------|--------|-------|
| Factual accuracy | pass | No unsupported claims kept; one partial claim attributed to Noma |
| Originality | pass | Own framing and checklist; first headline draft too close to a dev.to title ("Your security logs can give an agent orders"), replaced with "When a log line becomes a prompt" |
| Writing | pass | Hook first line, short paragraphs, numbered chain, 4 bullets, question, 5 hashtags; 2,786 characters |
| Relevance | pass | AI agents / MCP security for engineers |
| Image quality | pass | 1920x1080 rendered locally; headline, subtitle, chips, footer fit with no overlap |
| Sources | pass | Two primary (Kong advisory, CVE record) + repo notice, two secondary news outlets; Noma's own post not found |
