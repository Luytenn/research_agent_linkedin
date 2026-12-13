The attacker who broke into PostHog between December 6 and 8 went looking for secrets, and walked out with 329 AI provider keys from query logs and AI traces.

PostHog published its incident report on December 11. The attacker chained several bugs found by reading PostHog's open source code. The first was in PostHog's own MCP server, which let requests reach internal services. A SQL injection in a deprecated internal endpoint and a validation bug gave elevated access. From there, the attacker reached a data warehouse server and searched 14 days of query logs and internal AI traces for secrets.

Where did the keys come from? Customers pasting keys into the setup wizard or SQL queries. Customers' own users, whose keys showed up in LLM traces sent to PostHog. And PostHog's own AI features, whose stored traces contained keys. In PostHog's words: "If a trace contained a key, our copy contained it too." The keys: 250 Google, 26 OpenAI, 25 Anthropic, 13 Groq, 12 OpenRouter, 3 xAI. The attacker also viewed names and emails of 321 customers.

This is not a one-off. In May, Braintrust, an AI evaluation and observability platform, asked all customers to rotate org-level AI provider keys after an AWS account breach. In October, the Cloud Security Alliance analysed LiteLLM's account of an internal deployment that logged request and response bodies from Claude Code sessions, which may have exposed engineers' GitHub tokens. In LiteLLM's account, those tokens became the foothold for a poisoned release; parts of that chain are unconfirmed.

My read: we treat prompts and tool calls as debugging data, but agents put secrets in them. Observability becomes an unplanned credential store with weaker controls.

What I'd check this week:
- Is prompt and response capture on by default? In PostHog's SDKs it is; their privacy mode drops inputs and outputs and keeps metadata like model, tokens, cost and latency. Turn content on only where you need it.
- Redact keys on the client, before a trace is exported.
- Assume anything ever written to a trace is exposed. Rotate at the source service, as PostHog advises.
- Treat MCP servers as internet-facing code. Here one was the first link.

Which of your tools keeps a full copy of every prompt your agents send?

#AIAgents #LLMOps #Observability #AppSec #MCP #DevSecOps

Sources:
1. PostHog Security Team, "PostHog got attacked. Here's what we're doing about it" (Dec 11, 2026): https://posthog.com/blog/posthog-attack-dec-2026
2. PostHog docs, AI Observability privacy mode: https://posthog.com/docs/ai-observability/privacy-mode
3. SecurityWeek, Braintrust breach and AI provider key rotation (May 8, 2026): https://www.securityweek.com/ai-firm-braintrust-prompts-api-key-rotation-after-data-breach/amp/
4. Cloud Security Alliance, "LiteLLM 1.107.0: When Model-Gateway Logs Become the Credential Store" (Oct 23, 2026): https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-1107-gateway-log-token-compromise/
