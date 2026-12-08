# Review: Android Studio Stingray 1 / AGP 9.6 test suites draft

## Fact-check (fact-checker agent definition, applied inline against fetched primary sources)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Stingray 1 in Canary; Canary 5 on Dec 3 with AGP 9.6.0-alpha08 | [4] | supported | |
| Test suites listed in Stingray 1 release notes | [1] | supported | |
| `testOptions.customSuites`; own source set, deps, JUnit Platform engines, target variants | [1][2] | supported | |
| Sources in `src/<suiteName>/` | [3] | supported | |
| JUnit 5 host, Robolectric via vintage, instrumented on device | [2][3] | supported | |
| Suite does not inherit `testImplementation` | [3] | supported | |
| Task `testDebugUnitSuiteDefaultTestSuite`; HTML, JUnit XML, optional JaCoCo | [2][3] | supported | |
| Experimental, `android.experimental.testSuiteSupport=true` | [2] | supported | |
| AGP 9.6.0-alpha03+, Gradle 9.7.1+, JDK 17 | [2][3] | supported | JDK "17 or higher" |
| Studio doesn't support custom suites yet; unresolved refs; run via Gradle | [2] | supported | |
| Always rerun, no build cache | [2] | supported | |
| `check` doesn't run suites unless `withTestTaskProviders` | [2] | supported | |
| Model Assignment: large model for Agent Mode, faster for commit messages / next edit prediction | [1] | supported | |
| Compose Preview Screenshot Testing with HTML reports | [1] | supported | |
| "Easy to split across CI jobs", "where Android testing is heading", "try on one module" | n/a | opinion | framed as the author's take |

Dropped: none. Not claimed: Stingray 1 release date beyond Canary 1/5 posts; any stable timeline.

## Checklist
- Accuracy: pass
- Originality: pass (own framing around the test/androidTest split; no copied text)
- Writing: pass (hook first line, short paragraphs, bullets, question, 5 hashtags, ~2,630 chars)
- Relevance: pass (Android, Gradle, testing)
- Image quality: pass (opened PNG: 1920x1080, headline, subtitle, chips and footer fit, no clipping)
- Sources: pass (4 official Google pages + 1 extra Google blog post)

Result: ready for review. Status: draft.

## Facebook publish
Attempted once with --publish at 2026-12-08 18:18 Lima. Exit 1: Graph API OAuthException 190/463, Page access token expired 2026-12-08 13:00 PST. Not retried. Dry run also crashes (KeyError 'approval') when approval comes from the standing policy; the --publish path is unaffected.
