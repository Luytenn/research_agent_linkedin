# Review

## Fact-check (fact-checker agent definition)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Dec 4: Fusion (Max) reported at top of AA index v2.1 | daily.dev, FourWeekMBA | supported (secondary) | AA page confirms score but shows no rank; worded "was reported" |
| Score 60, $4.13/task, 29.8 min/task, v2.1 | Artificial Analysis Copilot page | supported | |
| Just ahead of single-model agents running Gemini and Claude | daily.dev (Gemini 4 Neon 2nd), FourWeekMBA (Claude Fable 5.2 3rd) | supported (secondary) | |
| GA since Oct 28; Standard/High/Max | GitHub Changelog | supported | |
| Single / Cascade / Critique definitions | GitHub Changelog, HydraFusion blog | supported | critic read-only, different family, revise once: HydraFusion blog |
| CheckpointBench 77.5% at $8.50 vs Opus 5 77.6% at $24.10 | HydraFusion blog | supported | internal GitHub benchmark, stated as such |
| Best results on first-turn single-prompt; multi-turn future work | HydraFusion blog | supported | |
| Opacity a common complaint | daily.dev | supported | softened from "most common" |
| Billed per model at standard rates; 30% discount time-limited | GitHub Changelog | supported | |
| Only uses models allowed by enterprise/org policy | GitHub Changelog | supported | |
No unsupported numbers remain. Vendor "72% lower cost" claim excluded.

## Checks
- Accuracy: pass
- Originality: pass (own framing and practical takeaway; no copied text)
- Writing: pass (hook first line, short paragraphs, question, 5 hashtags, 2,8xx characters)
- Relevance: pass (AI agents, engineering automation)
- Image: pass (1920x1080, headline and subtitle fit, chips and footer legible; inspected)
- Sources: pass (2 primary GitHub, 2 Artificial Analysis, 1 secondary)

Result: ready as draft.

## Facebook publish
Attempted once on 2026-12-08 19:19 America/Lima: exit 1, Graph API HTTP 400 OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
Note: dry-run mode of scripts/publish_facebook.py raises KeyError 'approval' when the standing policy is used and metadata has no approval block (publish path unaffected).
