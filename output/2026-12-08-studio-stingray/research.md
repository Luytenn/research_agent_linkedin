# Research: Android Studio Stingray 1 Canary and AGP 9.6 test suites

Date (America/Lima): 2026-12-08
Category: Android

## Why this topic
Not covered in the last 30 days (memory/topics.md has Android 18 beta 1, Compose 1.13, Kotlin 2.5.0, Claude Code, prompt injection). Stingray 1 Canary 5 shipped 2026-12-03 and its release notes introduce a structural change to how Android tests are organised.

## Facts (from primary sources)
- Stingray 1 Canary 1: 2026-11-16, AGP 9.6.0-alpha04 [5]. Canary 5: 2026-12-03, AGP 9.6.0-alpha08; post lists fixes only and points to the preview release notes [4].
- Stingray 1 release notes list: AGP test suites, Compose Preview Screenshot Testing tool (HTML reports), Model Assignment, Publish to Google Play for testing [1].
- Test suites: named suites in `testOptions.customSuites`; each has own source sets, dependencies, JUnit Platform engines, target variants [1][2].
- Experimental; enable with `android.experimental.testSuiteSupport=true`; requires AGP 9.6.0-alpha03+, Gradle 9.7.1+, JDK 17+, app or library module (Rabbit 3 Canary 3+) [2][3].
- Suite types: unit (hostJar: JUnit 5, JUnit 4 via vintage, Robolectric), instrumented (testApk), screenshot (`testOptions.screenshotTests`), backup/restore, Journeys, custom/mixed [2].
- Suite does not inherit `testImplementation` [3]. Sources in `src/{suiteName}/kotlin` [3].
- Task: `test{Variant}{SuiteName}{Target}TestSuite`, e.g. `testDebugUnitSuiteDefaultTestSuite`; HTML, JUnit XML, optional JaCoCo (`codeCoverage = true`) [2][3].
- Limitations: Studio does not support custom suites yet (unresolved references, run with Gradle); tasks always rerun, not from build cache; `test`/`connectedCheck`/`check` do not run suites unless wired with `withTestTaskProviders`; not supported in KMP library or com.android.test modules [2].
- Model Assignment: different models per task type (large model for Agent Mode reasoning, faster for commit messages / next edit prediction); Settings > Tools > AI > Model Providers > Model Assignment [1].

## Opinions (author's, labelled in post)
- "Try it on a branch of one module"; "suites as first-class units is where Android testing is heading".
