# Review: Claude Code guardrail changes draft

## Fact-check (fact-checker agent definition, applied inline)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| 2.1.339 on Dec 7, 2.1.340 on Dec 8 | [1], [2] | supported | GitHub lists v2.1.339 07 Dec; 2.1.340 only in changelog so far |
| Accept edits asks before every `mv`; headless/background/scheduled need `Bash(mv *)`-style allow rule | [1] | supported | verbatim in 2.1.340 Changed |
| Permission docs still list `mv` as auto-approved | [3] | supported | doc lags the changelog |
| Auto mode blocks flagged MCP browser/simulator actions (Playwright clicks) even if a rule allows them | [1] | supported | verbatim |
| Built-in safety check ending; warning for direct/gateway sessions without server-side check | [1], [2] | supported | verbatim in 2.1.339 |
| Warning about hooks that edit tool input | [1], [2] | supported | |
| Server-side check runs as part of the session's model requests | [3], [4] | supported | |
| Gateway must forward `anthropic-beta` + `safeguards`, keep `safeguard_results` | [4] | supported | |
| Gateway + API stops accepting fallback => approve each action | [4] | supported | |
| `/status` "Auto mode server" row Enabled | [4] | supported | |
| "sensible direction", "proxy is part of safety story" | n/a | opinion | framed as opinion |

Dropped: no date for when the built-in check actually ends (not stated in any source), so the post says only "is ending".

## Checklist
- Accuracy: pass
- Originality: pass (own framing around unattended runs; no copied paragraphs)
- Writing: pass (hook first line, short paragraphs, question, 5 hashtags, ~2,570 chars, under 3,000)
- Relevance: pass (Claude Code, AI agents, automation)
- Image quality: pass (opened PNG; headline, subtitle, 4 chips and footer fit, no clipping)
- Sources: pass (4 official Anthropic pages + official GitHub releases)

Result: ready. Status: draft.

## Facebook publish
Ran `scripts/publish_facebook.py --publish` once at 2026-12-08 22:20 UTC. Exit 1: Graph API HTTP 400, OAuthException
190/463, the Page access token expired at 13:00 PST. Not retried. Draft stays unpublished.
Retry at Juan's request (2026-12-08 23:4x UTC) with a working token: published, post 1479553115242043_122101453863574360.
