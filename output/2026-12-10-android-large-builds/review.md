# Review: 2026-12-10 Android large-project build guidance

## Fact-check (fact-checker agent definition, applied inline)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Published Dec 9 by AndroidX team | [1] | supported | Author Aurimas Liutikas, AndroidX |
| Hundreds or thousands of modules | [2] | supported | |
| Shaped by feedback from large-build practitioners | [1] | supported | "real-world experience from large projects in the community" |
| Avoid product flavors; IDE only indexes active variant; separate app modules | [2] | supported | verbatim |
| Disable debug build type in libraries, test release, test what you ship | [2] | supported | verbatim |
| App module only an Application subclass building DI graph; parallel + cache | [2] | supported | |
| ~15 vs ~93 tasks | [2] | supported | "15 or so", "93 or so" |
| allprojects/subprojects couple modules, violate Isolated Projects | [2] | supported | verbatim |
| Smallest -Xmx, GC under 5%, set MaxMetaspaceSize because jvmargs replaces defaults | [2] | supported | |
| Isolated Projects incubating; dropped "unsafe" prefix in 9.7 | [2][3] | supported | |
| Google prefers typed binary plugins; Gradle says precompiled quicker to create | [2][4] | supported | small-build tradeoff labelled as opinion ("can") |
| Functional tests; Gradle Profiler scenarios clean, ABI change, CC hit/miss | [2] | supported | "on a schedule" paraphrases "run regularly" |
| "16 GB" | none | n/a | rhetorical, not attributed to any source |

No unsupported claims remain. No statistics beyond the 15/93 task counts and the 5% GC target.

## Checks
- Accuracy: pass
- Originality: pass (own framing, practical checklist, caveats from cross-reading Gradle docs)
- Writing: pass (hook first line, short paragraphs, question, 5 hashtags, under 3,000 characters)
- Relevance: pass (Android, Kotlin, engineering productivity)
- Image: pass (rendered locally, 1920x1080, text fits; subtitle wraps with a short second line, acceptable)
- Sources: pass (2 official Android, 2 official Gradle; companion repo unread due to fetch rate limit)
