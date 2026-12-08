# Review: Kotlin 2.5.0 draft

## Fact-check (fact-checker agent definition, applied inline)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| 2.5.0 shipped December 2 | [2], [4] | supported | |
| Kotlin/Wasm Stable, ready for production | [1], [2] | supported | quote: "Stable and ready for production use" |
| Unused return value checker on by default in `check` mode | [1] | supported | |
| `check` warns on marked functions incl. most of stdlib; warning not error | [3] | supported | |
| `val _ =`, `@MustUseReturnValues`, `full` mode | [3] | supported | |
| Pre-17 JDK is a compilation error, bypass flag removed in 2.5.20 | [1] | supported | |
| Minimum AGP 8.8.2; Gradle 8.14 to 9.8.1 | [1] | supported | |
| Name-based destructuring default in only-syntax mode, syntax semantics | [1] | supported | |
| Swift export Beta | [1], [4] | supported | |
| Full value classes experimental | [1] | supported | [4] says Alpha; primary label used |
| "warnings-as-errors will surface it fast" | n/a | opinion | framed as opinion |

Dropped: Tproger's claim about inline value classes requiring `inline`/`@JvmInline` (not verified in primary source).

## Checklist
- Accuracy: pass
- Originality: pass (own framing, Android-team angle, no copied text)
- Writing: pass (hook first line, short paragraphs, question, 5 hashtags, ~2,150 chars)
- Relevance: pass (Kotlin/Android)
- Image quality: pass (opened PNG; title, subtitle, chips, footer fit with no clipping)
- Sources: pass (3 official JetBrains docs pages + 1 news outlet)

Result: ready for human review. Status: draft.
