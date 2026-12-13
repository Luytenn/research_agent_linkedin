# Review: 2026-12-13 CocoaPods trunk read-only and KMP SwiftPM import

## Fact-check (fact-checker method)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Since Dec 2 trunk accepts no new pods or versions | [1][8] | supported | plan date Dec 2; switch confirmed 02:00 Dec 3 JST = Dec 2 UTC |
| Planned since late 2024 | [1] | supported | post dated 2024-11-30 |
| Pushing a new podspec is rejected | [8] | supported | 403 on pod trunk push |
| Existing pods stay installable | [1][8] | supported | |
| Firebase 12 last major on CocoaPods | [3] | supported | verbatim |
| Firebase 13.0.0 Oct 7, SPM + binary only | [2] | supported | |
| 13.x crash and security fixes | [2] | supported | 13.3.0 Auth/FCM crash fixes, eMudhra root removal |
| Google Mobile Ads did the same | [4] | supported | no new versions on CocoaPods after Dec 2 |
| SwiftPM import: swiftPMDependencies {} in kotlin {}, exposes Objective-C APIs | [5] | supported | |
| Alpha, documented against Kotlin 2.5 Gradle plugin | [5] | supported | docs use 2.5.0-RC2 |
| Export as Swift package unsupported; dynamic framework linker errors, isStatic = true | [5] | supported | |
| Three-step migration | [6] | supported | |
| Agent skill name, review + test warning | [7] | supported | |

No unsupported claims kept. Takeaways are labelled as my take.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: a registry freeze becomes a Gradle change for KMP; checklist for Android-first owners of the shared module)
- Writing: pass (hook first line, short paragraphs, 3 bullets, question, 5 hashtags, 2,810 characters incl. sources)
- Relevance: pass (Kotlin Multiplatform, Firebase, agent-assisted migration)
- Image quality: pass (1920x1080, headline two lines, subtitle two lines, 4 chips, footer readable, no overlap)
- Sources: pass (primary: CocoaPods blog, Firebase release notes and docs, Google Ads blog, Kotlin docs; one news confirmation)
