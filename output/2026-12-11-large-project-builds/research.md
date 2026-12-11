# Research: Google's opinionated build guidance for very large Android projects

Date (America/Lima): 2026-12-11
Category: Android

## Why this topic
Published Dec 9, 2026 on the Android Developers Blog, with a new guide page updated the same day. Not in memory/topics.md. Closest past topics are the R8 keep-rules threshold (2026-12-10, release shrinking, not build speed) and Kotlin 2.5.0 (2026-12-08, compiler). Gradle build structure has not been covered in the last 30 days.

## Facts (from sources)
- Blog post "Opinionated Build Guidance for Large Projects", Dec 9, 2026, Aurimas Liutikas (AndroidX). Says build performance becomes one of the biggest challenges as apps grow and docs previously offered few specifics; guidance based on community experience; links new guide, android/build-snippets repo, and updated troubleshooting pages (optimize build, dependency resolution errors, AGP troubleshooting, Build Analyzer). No numbers in the post itself.
- Guide "Best practices for very large projects" (last updated 2026-12-09):
  - gradle.properties: org.gradle.jvmargs example -Xmx8g -XX:MaxMetaspaceSize=1g -Dfile.encoding=UTF-8 -XX:+HeapDumpOnOutOfMemoryError; default -Xmx512m and MaxMetaspaceSize=384m; pick the smallest -Xmx that finishes with under 5% of build time in GC; set both because jvmargs replaces defaults.
  - org.gradle.caching, org.gradle.parallel, org.gradle.tooling.parallel, org.gradle.configuration-cache, org.gradle.configuration-cache.parallel, org.gradle.configuration-cache.read-only (ephemeral CI); Isolated Projects incubating: org.gradle.unsafe.isolated-projects below Gradle 9.7, org.gradle.isolated-projects from 9.7.
  - Convention plugins: prefer typed binary plugins over precompiled script plugins; includeBuild("build-logic"); avoid allprojects/subprojects (break Isolated Projects, unmodeled coupling). Settings convention plugin with FAIL_ON_PROJECT_REPOS and foojay toolchain resolver.
  - Functional tests for build logic rather than ProjectBuilder unit tests.
  - Kotlin/JVM modules for non-Android logic: ~15 tasks for :lib:build vs ~93 as an Android library. Android modules may depend on JVM modules, not the reverse.
  - Apply plugins selectively (direct, feature plugins, custom DSL with disallowChanges()).
  - Minimal app module: Application subclass initializing DI; @HiltAndroidApp must be in the app module; better parallelization and finer cache entries.
  - Don't use product flavors: slow IDE sync, IDE indexes only the active variant; use app-common + app-fire/app-water modules with distinct applicationIds.
  - Disable debug build type in libraries: testBuildType = "release", beforeVariants disable debug; app debug matchingFallbacks += "release".
  - Avoid experimental type-safe project accessors (recompilation issues on add/remove/rename).
  - Automate dependency updates (e.g. Renovate; no endorsement).
  - Benchmark with Gradle Profiler: cleanBuild, abiChange, configurationCache (--dry-run), configurationCacheMiss, ideSync scenario.
  - Profile a specific slow task with JFR via jcmd (JFR.start / JFR.stop), not ./gradlew build.
- Optimize your build speed (updated 2026-12-08): configuration cache check via Build Analyzer; non-transitive R classes default since AGP 8.0; migrate kapt to KSP; avoid dynamic versions; example heap -Xmx4g; raise heap in small steps if GC > 5%.
- Gradle Isolated Projects docs (9.9.3): incubating since 9.7.0; org.gradle.isolated-projects=true or --isolated-projects; forbids cross-project mutable state access and allprojects/subprojects configuration; enables configuration cache and parallel configuration cache automatically.
- android/build-snippets: Apache-2.0; folders best-practices/, gradle/, troubleshooting/; snippets used in Android build docs.

## Opinions / interpretation (ours)
- The structural rules (module graph) matter more than gradle.properties flags.
- Teams should put a Gradle Profiler scenario in CI to measure changes.

## Not used
- The two heap examples differ (8g in the large-projects guide, 4g on the optimize page); post states the 5% GC rule instead of a number.
- Any claim about specific Google samples (e.g. Now in Android) adopting or not adopting these rules: not verified.
