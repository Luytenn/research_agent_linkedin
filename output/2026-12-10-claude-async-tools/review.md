# Review

## Fact-check (fact-checker agent definition, applied in-run)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Dec 9: GA on Messages API, public beta in Managed Agents | [1][2] | supported | |
| App answers with tool_result status "running", Claude keeps working, later result with same tool_use_id | [2][3][4] | supported | |
| Wait tool wait_20261101, declared and answered by the app, called when nothing else to do | [1][2][4] | supported | |
| API keeps no connection open, no timeout, no tracking; state from conversation only | [3] | supported | near-verbatim |
| App enforces max_wait_seconds | [4] | supported | "doesn't enforce it, so your application applies the limit" |
| Keep first running result short; outcome-like text can make Claude treat call as finished | [4] | supported | |
| One result per call per message; nothing after final result | [4] | supported | |
| failed result only tells Claude the call ended; stop work in own code | [5] | supported | |
| Late results widen prompt-injection window; enforce approvals in own code/records | [6] | supported | |
| Minutes-long tools; seconds-long use ordinary results (extra request/response) | [3] | supported | |
| Custom tools only on Messages API | [4] | supported | eligible-calls list |
| Not in batch requests | [1] | supported | |
| Not HIPAA eligible | [3] | supported | |
| capabilities.async_tools.supported in Models API | [2][3] | supported | |

Dropped: "20-minute test suite" example (secondary only, replaced with "long test run"); SDK version numbers (secondary only); Opus 4.8+ model floor (primary changelog says so, but docs list "limited support for other models"; post tells readers to check the Models API instead).

## Checklist
- Accuracy: pass. Every claim traced to Anthropic primary pages.
- Originality: pass. Own framing (app owns the waiting, state-machine checklist, distributed-systems take).
- Writing: pass. Hook first line, short paragraphs, 4 bullets, question, 5 hashtags, 2,764 characters (under 3,000).
- Relevance: pass. Claude / AI agents.
- Image quality: pass. 1920x1080, rendered locally, opened and checked: headline (3 lines) and subtitle fit, 4 of 5 chips shown (script drops overflow), footer legible, no overlap with motif.
- Sources: pass. 6 primary in post, 1 primary + 2 secondary cross-checks.

## Publishing
- Facebook: `publish_facebook.py --publish` ran once at 2026-12-10T06:19:27Z, exit 1: Graph API HTTP 400 OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
- Dry run (no `--publish`) crashes with KeyError 'approval' when the standing policy is used and metadata has no approval block (script bug, publish path unaffected). Not changed in this run.
