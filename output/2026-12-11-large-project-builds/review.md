# Review: 2026-12-11 large-project builds

## Fact-check (fact-checker agent definition, run inline against the cited sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Dec 9, AndroidX team, guide built from community experience, companion repo | blog | supported | author Aurimas Liutikas, AndroidX |
| android/build-snippets is Apache-2.0 | GitHub repo | supported | |
| JVM module ~15 tasks vs ~93 as Android library for :lib:build | guide | supported | "about" kept |
| Replace flavors with app-common + per-variant app modules, own applicationId | guide | supported | |
| Flavors slow IDE sync; IDE indexes only active variant | guide | supported | |
| Disable debug in libraries, testBuildType release, app debug release fallback | guide | supported | matchingFallbacks |
| Minimal app module, @HiltAndroidApp there, parallelism and finer cache entries | guide | supported | |
| Typed binary convention plugins in included build-logic; allprojects/subprojects break Isolated Projects | guide, Gradle docs | supported | |
| Avoid type-safe project accessors | guide | supported | |
| Cache, parallel, config cache + parallel, read-only on ephemeral CI | guide | supported | |
| Isolated Projects incubating, org.gradle.isolated-projects from 9.7 | guide, Gradle docs | supported | |
| Smallest -Xmx with GC under 5%; jvmargs replaces defaults so set metaspace | guide, optimize page | supported | "not use 8 GB" refers to guide example -Xmx8g |
| Gradle Profiler scenarios incl. clean, ABI change, CC hit/miss, IDE sync | guide | supported | |
| Profile one slow task with JFR via jcmd, not whole build | guide | supported | |
Unsupported claims removed: none added; "parallel storing" wording replaced with "parallel configuration cache" to match the property name.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: module graph before flags; CI profiler scenario takeaway)
- Writing: pass (hook first line, short paragraphs, 5 bullets, question, 5 hashtags, 2,970 characters)
- Relevance: pass (Android, Gradle, Kotlin build engineering)
- Image quality: pass (1920x1080, text fits; re-rendered once to remove an orphaned subtitle word)
- Sources: pass (primary: Android Developers blog and docs, Gradle docs, Google GitHub repo)
