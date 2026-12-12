# Review

## Fact-check (fact-checker procedure, each claim against its cited source)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Change made Dec 11, 2026 | Claude changelog | supported | |
| No longer from posted incidents; share of successful requests | Claude changelog | supported | |
| Five-minute windows | Claude changelog; AlphaSignal | supported | |
| Per API model class, claude.ai, Claude Code | Claude changelog | supported | |
| 5xx incl. 529 are failures; 4xx incl. 429 excluded | Claude changelog | supported | |
| SLAs unchanged; incident-based number still shown | Claude changelog | supported | |
| Old method counted partial outage as flat 30% unavailable | AlphaSignal | supported (secondary) | Attributed to AlphaSignal in the post; not in primary changelog |
| JSON at assets.claude.ai with daily bands and monthly figures | changelog; availability.json | supported | |
| Nov: 99.97% Haiku/Sonnet/Opus-class, 99.9% Fable-class | availability.json uptime_monthly 2026-11 | supported | |
| 99.9 vs 99.97 ~ three times as many failed requests | own arithmetic (0.10 / 0.03) | supported | Wording fixed from "large gap" to a computed figure |
| Provider metric vs your SLI; 429/529 advice | n/a | opinion | Framed as "What I would do" |
No unsupported claims remain. No contradictions found between sources.

## Checklist
- Accuracy: pass. All numbers from the primary changelog or the JSON feed; one methodology detail (30%) attributed to AlphaSignal.
- Originality: pass. Own angle (provider uptime vs your feature SLI, 429/529 split); no copied text.
- Writing: pass. Hook first line, short paragraphs, 3 takeaways, question, 5 hashtags, ~2,410 characters.
- Relevance: pass. Claude / production engineering on LLM APIs.
- Image: pass. 1920x1080 rendered locally; headline, subtitle, 4 chips and footer fit, no overlap.
- Sources: pass. Two primary Anthropic sources plus one secondary outlet.
