# Research: Your LLM traces are a key store (PostHog attack, Dec 6-8, 2026)

Date: 2026-12-13 (America/Lima). Category: AI Agents.

## Why this topic
PostHog's incident report (Dec 11) is new and not covered in memory/topics.md in the last 30 days.
Earlier agent-credential posts covered config folders on developer machines (Mops Stealer, Dec 12) and
CI keys; this one is about observability and trace stores as an unplanned credential store, with
an MCP server as the entry point. Braintrust (May) and LiteLLM (Oct) were never covered.

## Facts (by source)
### PostHog incident report, Dec 11, 2026 (primary)
- Dec 6-8, 2026; attacker chained bugs found by reading PostHog's public source code.
- Dec 6 19:35 UTC first successful request via a bug in PostHog's MCP server that let requests reach internal services.
- Deprecated internal endpoint with SQL injection: 32 queries against US database, elevated account access; validation logic bug raised access further.
- Connected to a data warehouse server; searched 14 days of query logs and internal AI traces for secrets.
- 329 AI provider keys: Google 250, OpenAI 26, Anthropic 25, Groq 13, OpenRouter 12, xAI 3.
- Key sources: setup wizard / SQL queries pasted by customers; customers' users' keys in LLM traces sent to PostHog; PostHog's own AI features storing traces. Quote: "If a trace contained a key, our copy contained it too."
- Names and emails of 321 customers viewed; <0.5% of orgs affected; no evidence product data downloaded.
- Remediation: MCP route closed Dec 8 14:28 UTC, all US/EU users signed out, tokens revoked, provider key revocation, planned automatic secret removal from AI data, default-deny internal traffic.
- Customer advice: never put secrets in prompts/events/traces; if you did, replace at the source service.
### PostHog docs: AI Observability privacy mode (primary, undated)
- Privacy mode excludes $ai_input and $ai_output_choices (and system prompts, span inputs/outputs, errors); keeps model, provider, tokens, cost, latency, status. Off by default in Python/Node SDKs (client privacy_mode / privacyMode, per-request posthog_privacy_mode).
### SecurityWeek, May 8, 2026 (secondary)
- Braintrust (AI evaluation and observability platform): attackers accessed an AWS account; recommended all customers rotate org-level AI provider keys as a precaution; one customer affected, three reported usage spikes.
### Cloud Security Alliance research note, Oct 23, 2026 (analysis)
- LiteLLM believes an internet-exposed internal deployment logged request/response bodies from Claude Code sessions; tokens "may appear in LiteLLM logs"; in LiteLLM's account three engineers' GitHub CLI tokens became the foothold for malicious litellm 1.107.0; parts unconfirmed. Recommends content logging off unless reviewed exception, scanning logs and observability stores for tokens.

## Opinions (author's)
- Observability backends become unplanned credential stores with weaker controls.
- Client-side redaction before export; MCP servers treated as internet-facing code.

## Not used
- HOL / Dev.to / aggregator write-ups (low reliability, promotional). The Cyber Express $600K figure (secondhand).
