# Research: Android best practices for very large builds (2026-12-10)

## Why this topic
New official Android guidance published 2026-12-09. Build performance and Gradle structure have not been covered in the last 30 days (memory/topics.md). Relevant to Android and Kotlin engineers.

## Facts (from sources)
- Blog post 2026-12-09 by Aurimas Liutikas (AndroidX): teams report build performance among their biggest challenges as apps grow; docs previously had few specifics; new opinionated guidance based on real-world experience from large projects; thanks Tony Robalik (Faster Builds, LLC). Links new guide, android/build-snippets repo, and updated troubleshooting pages. [1]
- Guide (updated 2026-12-02) targets projects with hundreds or thousands of modules. [2]
- gradle.properties: build cache, parallel, tooling parallel, configuration cache (+ parallel), read-only configuration cache suggested for ephemeral CI, isolated projects (property renamed in Gradle 9.7). [2]
- jvmargs: "pick the smallest value necessary ... spending less than 5% of total build duration in garbage collection"; setting jvmargs replaces defaults, so set -Xmx and MaxMetaspaceSize. [2]
- Isolated Projects "considered incubating and is subject to change". [2] Gradle docs: incubating, promoted from experimental in 9.7.0, stable property names preferred, .unsafe deprecated; allprojects/subprojects configuring other projects not allowed. [3]
- Convention plugins: prefer typed binary plugins over precompiled script plugins (easier to structure, debug, test); "configuration inversion" instead of allprojects/subprojects. [2] Gradle: convention plugins in included build-logic over buildSrc; precompiled are "quicker to create than binary plugins". [4]
- Settings convention plugin to centralize class loading; FAIL_ON_PROJECT_REPOS. [2]
- Functional tests for build logic. [2]
- JVM modules for non-Android logic: ~15 tasks vs ~93 tasks for Android library. [2]
- Keep app module minimal: ideally only an Application subclass initializing DI graph (Hilt example). [2]
- Avoid product flavors: slow IDE sync, refactoring harder, IDE only indexes active variant; use separate app modules. [2]
- Disable debug build type in library modules, testBuildType = "release", app debug matchingFallbacks += "release". [2]
- Avoid experimental type-safe project accessors; automate dependency updates (e.g. Renovate, not endorsed); Gradle Profiler scenarios cleanBuild, abiChange, configurationCache, noConfigurationCache, separate IDE sync; JFR via jcmd on a specific slow task. [2]

## Opinions / interpretation (ours)
- Framing as "habits to unlearn".
- The binary vs precompiled plugin tradeoff may favour precompiled plugins on small builds (supported by Gradle wording, our inference about small builds).
- Treat Isolated Projects as an experiment with a rollback plan (inference from incubating status).

## Not used
- No build-time improvement numbers exist in the sources; none claimed.
- build-snippets repo contents (not read).
