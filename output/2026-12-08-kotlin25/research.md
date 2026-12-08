# Research: Kotlin 2.5.0 (2026-12-08)

## Why this topic
Last 30 days in memory/topics.md: prompt injection against AI agents, Compose 1.13, Android 18 beta 1.
Kotlin language releases are not covered. Kotlin 2.5.0 (language release) shipped 2026-12-02, so it is new and relevant to Android engineers.

## Facts (from primary sources)
- Kotlin 2.5.0 released 2026-12-02; "a language release featuring Stable Kotlin/Wasm" (releases page).
- Unused return value checker enabled by default in `check` mode. `check` warns on ignored results of marked functions, "including most functions in the Kotlin standard library"; own code covered only with `@MustUseReturnValues`. `full` treats all project functions as marked. It reports warnings, not errors. Suppress per call with `val _ = ...` or per function with `@IgnorableReturnValue`. Gradle: `returnValueCheckerMode`, `returnValueCheckerModeForTests`.
- Compiler JDK: 2.5.0 introduces a compilation error toward requiring JDK 17 to run the compiler; bypass `-Xallow-pre-17-runtime-jdk`, removed in 2.5.20 "when JDK 17 becomes mandatory".
- Minimum AGP 8.8.2. Fully compatible with Gradle 8.14 through 9.8.1.
- Name-based destructuring in `only-syntax` mode is the default: `val (x, y)` stays positional, `(val x, val y)` is name-based.
- Kotlin/Wasm Stable "and ready for production use".
- Swift export Beta with new `export { swift {} }` DSL; SwiftPM import Beta.
- Full value classes experimental (`-Xfull-value-classes`).
- Java 28 bytecode support; Xcode 27 support.

## Secondary coverage
- Tproger (2026-12-03) headline: stable Kotlin/Wasm and Java 28. Calls full value classes "Alpha" and mentions a Valhalla flag; primary page labels them Experimental, so the post uses "experimental".
- Tproger also says inline value classes must now declare `inline` or `@JvmInline`; not confirmed on the primary page in this run, so it was left out.

## Opinions (author's)
- The build-visible changes (warnings, JDK, AGP) matter more day-to-day for Android teams than Wasm going Stable.
- Suggested action: trial branch, cleanup task for warnings, fix CI JDK before 2.5.20.

## Not found
- No JetBrains blog "Kotlin 2.5.0 released" post surfaced in search; GitHub releases page snapshot was stale (showed only 2.5.0-Beta1). Not cited.
