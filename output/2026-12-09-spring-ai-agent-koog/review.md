# Review (2026-12-09, Spring AI Agent and Koog)

## Fact check (fact-checker method)
| Claim | Source | Verdict |
|-------|--------|---------|
| Spring AI Agent 0.8.0 released Dec 3, experimental, Java and Kotlin, with JetBrains | [1][3][4] | supported |
| Koog gets no new features, Apache 2.0, existing apps keep working | [2][4] | supported |
| One-year no-breaking-changes promise for stable modules holds | [4] | supported (secondary quoting JetBrains; primary page unreachable directly) |
| Agent<I, O>, records/data classes, ModelGraphAgent nodes incl. deterministic checks and human interrupts | [1] | supported |
| GraphAgent orchestrates subagents with parallel branches | [1] | supported |
| CheckpointFeature saves after every node and tool round, resume after crash or human approval | [1][4] | supported |
| Source<T> on virtual threads instead of Reactor chains | [1][4] | supported |
| Spring AI 3.0 target May 2027, project planned to merge, drops mandatory Reactor | [1] | supported |
| Spring owns Java core; JetBrains builds Kotlin DSL, still in progress; Flow planned | [2][3][4] | supported |
| Migrate after stable release; agent skills Q1 2027; not drop-in | [2][4] | supported |
| Android/KMP: no direct replacement; server Spring AI Agent over HTTP or MCP, ADK for Kotlin, Llamatik | [2][4] | supported ("HTTP or MCP" and "ADK for Kotlin" wording from [4]) |
| Incubating in spring-projects-experimental | [1][4] | supported |
No numbers without a source. GitHub repo could not be checked directly (outside this session's GitHub scope).

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing and per-audience takeaways, no copied text)
- Writing: pass (hook first line, short paragraphs, 3 bullets, question, 6 hashtags, 2883 characters)
- Relevance: pass (Kotlin, AI agents, Android/KMP impact)
- Image quality: pass (1920x1080; first render had a one-word orphan in the subtitle, re-rendered with a shorter subtitle; headline, subtitle, chips and footer readable)
- Sources: pass (three primary, one independent secondary; JetBrains posts read via a mirror because the original returned a client error)

## Facebook publish
Attempted once at 2026-12-09 08:19 (America/Lima): exit 1, Graph API OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
