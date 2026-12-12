A 429 from the Claude API is not downtime. Not on Anthropic's new status page, anyway.

On December 11, Anthropic changed how status.claude.com measures uptime. It is no longer derived from posted incidents. It is now the share of requests that succeed in each five-minute window, reported separately for each Claude API model class, claude.ai and Claude Code.

What counts: server errors, including 529 (overloaded), are failures. Client errors (4xx), including 429 (rate limited), are excluded. Customer SLAs don't change, and the old incident-based number is still shown next to the new one.

Why this is a real improvement: according to AlphaSignal, the old method counted a partial outage as a flat 30% unavailable, whatever share of requests actually failed. Request-based numbers track what clients saw. And the data is public: a JSON file at assets.claude.ai with daily bands and monthly figures. In November it showed 99.97% for the Haiku-, Sonnet- and Opus-class models, and 99.9% for the Fable class.

Why it is still not your availability: your users feel 429s, timeouts, slow responses and your own retry bugs. A provider metric that excludes rate limits answers "was the service healthy?", not "did my feature work?". Those are different SLIs, and your on-call needs the second one.

What I would do with this as an engineer building on LLM APIs:
- Track your own success rate per model, with 429 and 529 as separate series. They need different fixes: quota and backoff for one, retry or fallback for the other.
- Use the per-class numbers when picking a fallback model. 99.9% vs 99.97% means roughly three times as many failed requests.
- Pull the JSON into your incident reviews instead of screenshotting the status page.

How do you measure LLM provider availability today: their status page, or your own logs?

#Claude #SRE #Observability #LLMOps #SoftwareEngineering

Sources:
1. Claude status page uptime now measured by successful requests (Claude changelog, Dec 11, 2026): https://claude.com/changelog/status-page-uptime-from-requests
2. Claude availability data (JSON, data until Dec 11, 2026): https://assets.claude.ai/statuspage/availability.json
3. Anthropic Rebuilds Claude Uptime Tracking to Catch Real Request Failures (AlphaSignal, Dec 11, 2026): https://alphasignal.ai/news/anthropic-rebuilds-claude-uptime-tracking-to-catch-real-request-failures
4. Claude status page: https://status.claude.com/
