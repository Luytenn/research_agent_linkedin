# Research: Claude status page uptime now measured by successful requests

Date (America/Lima): 2026-12-12
Category: Claude

## Why this topic
Not covered in the last 30 days (memory/topics.md has no status page, uptime or SLI topic). Announced Dec 11, 2026. Practical for any team running production features on the Claude API: it changes what the provider's uptime number means and adds a public data feed.

## Facts
- Claude changelog, Dec 11, 2026: status page uptime is now based on the share of requests that succeed, rather than posted incidents; calculated in each five-minute window; reported separately for each Claude API model class, claude.ai and Claude Code. Server errors, including 529, count as failures. Client errors (4xx), including 429, are excluded. Customer SLAs don't change. Incident-based uptime is still shown. Daily ranges and monthly numbers are downloadable at assets.claude.ai/statuspage/availability.json.
- AlphaSignal, Dec 11, 2026: uptime = successful / eligible requests per five-minute bucket, averaged across the window; the old method estimated partial outages at a flat 30% unavailable; up to 12 months of raw availability data in the JSON file; 90-day history per component.
- availability.json (data_until 2026-12-11T15:00Z): groups with components; Claude API model classes Haiku-class (Haiku 5.5, 4.5), Sonnet-class (5.5, 5, 4.6, 4.5), Opus-class (5.5 ... 4.1), Fable-class (5.2, 5.1, 5). Monthly 2026-11: Haiku/Sonnet/Opus-class 99.97, Fable-class 99.9; claude.ai Conversations 99.97, Login and auth 99.99; Claude Code 99.97 (30-day 99.96). Daily bands: operational, degraded, partial_outage (null before 2026-05-01).
- status.claude.com (fetched Dec 12): 10 components (claude.ai, Console, API, Claude Code, Cowork, Government, Cloud Platforms, Platform on AWS, Microsoft Foundry, Google Cloud), 90-day bars, page text does not explain the method.
- AGI Hunt (Dec 12): aggregator echo of ClaudeDevs posts; no new facts.

## Derived (own arithmetic)
- 99.9% vs 99.97% success: 0.10% vs 0.03% failed, about 3.3x as many failed requests.

## Opinions (labelled in post as own view)
- Provider uptime excluding 429 is a service-health SLI, not your feature's availability SLI.
- Track 429 and 529 separately; use per-class numbers for fallback choice; use the JSON in incident reviews.
- AlphaSignal's view that client-side telemetry is still needed (author's recommendation).

## Not used
- Band thresholds in the JSON (meaning of 99 / 99.5 / 95 values not documented clearly).
