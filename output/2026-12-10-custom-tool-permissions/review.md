# Review

## Fact-check (fact-checker agent definition, applied in-run)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Dec 9: permission policies added to custom tools in Managed Agents; auto = server checks, always_ask = approve each | [1] | supported | near-verbatim |
| Beta | [2] | supported | managed-agents-2026-04-01 |
| July guide: permissions stop at server-run tools; quote "your application executes custom tools, so you already hold the decision" | [5] | supported | quote verbatim |
| Claude never runs a custom tool; your code runs it | [3] | supported | |
| Event carries evaluated_permission allow/ask/deny and how to handle each | [2] | supported | |
| Older tool runners and environment workers can run denied calls | [2] | supported | verbatim |
| Python 2.16.0+, TypeScript 1.16.0+, Go 2.17.0+ tool runners handle outcome | [2] | supported | |
| Server relies on tool name and description for custom tools under auto | [2] | supported | |
| Relayed end-user text counts as intent; tool results not intent but can be evidence for a condition | [2] | supported | |
| "auto is not a human checkpoint"; denial final, client cannot override; allowed calls unreviewed | [2] | supported | |
| API shows always_allow on custom tools with no policy; update ant before next ant apply | [1] | supported | |

No unsupported claims. Adjective "popular" for the July guide removed (no evidence); replaced with "community guide".

## Checklist
- Accuracy: pass. Every claim traced to Anthropic primary pages; one secondary source used only for historical contrast and quoted verbatim.
- Originality: pass. Own framing (server verdict vs client enforcement), own takeaways.
- Writing: pass. Hook first line, short paragraphs, 3 bullets, question, 5 hashtags, 2,947 characters (under 3,000).
- Relevance: pass. Claude / AI agents security.
- Image quality: pass. 1920x1080, rendered locally, opened and checked: 3-line headline and 2-line subtitle fit, 4 of 5 chips shown (script drops overflow), footer legible, no overlap with motif.
- Sources: pass. 4 primary, 1 secondary.
