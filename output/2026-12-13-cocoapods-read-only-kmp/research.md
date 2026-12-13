# Research: CocoaPods trunk is read-only; what KMP teams on cocoapods {} must do

Date: 2026-12-13 (America/Lima). Category: Kotlin/Compose (Kotlin Multiplatform).

## Why this topic
Last 30 days covered Kotlin 2.5.0, Swift export Beta and the Kotlin security digest, but not the
dependency side of KMP iOS builds. CocoaPods trunk went read-only on Dec 2, 2026 (confirmed by a
Dec 8 report), which directly affects KMP modules using the Kotlin CocoaPods Gradle plugin.

## Facts (with source)
- CocoaPods plan: test run Nov 2-6 2026; "December 2nd 2026: I will switch trunk to not accept new Podspecs permanently." Existing builds keep working; Specs repo/CDN keep operating. [1]
- Confirmed: trunk stopped accepting new podspecs from 02:00 Dec 3 JST (= Dec 2 UTC); `pod trunk push` returns 403; existing pods still fetch and build. [8]
- Firebase: "Firebase 12 is the final major version published to CocoaPods"; stopped publishing to CocoaPods in October 2026; existing versions remain. [3]
- Firebase Apple SDK 13.0.0 (Oct 7 2026): "Firebase is no longer distributed through CocoaPods"; SPM and binary distributions only; min iOS 15. 13.3.0 (Dec 9) has Auth/FCM crash fixes and a security update (removed eMudhra root). [2]
- Google Mobile Ads: after Dec 2, no new SDK or mediation adapter versions on CocoaPods; SPM and manual downloads only. [4]
- Kotlin SwiftPM import: Alpha; `swiftPMDependencies {}` in `kotlin {}`; imports Clang modules, so Objective-C APIs of Swift packages are usable from Kotlin; docs use Kotlin Multiplatform Gradle plugin 2.5.0-RC2. Limits: exporting a module using SwiftPM import as a Swift package not yet supported; dynamic frameworks may hit linker/runtime errors, fix `isStatic = true`. [5]
- Migration: (1) add swiftPMDependencies alongside cocoapods, (2) reconfigure Xcode for direct integration (integrateEmbedAndSign / integrateLinkagePackage), (3) `pod deintegrate` or remove the module line, remove `cocoapods {}` and plugin. [6]
- Agent skill `kotlin-tooling-cocoapods-spm-migration` from Kotlin/kotlin-agent-skills (`npx skills add`), shown with Junie, usable with other agents; "Junie can make mistakes", review the git history and test. [7]
- GitLive firebase-kotlin-sdk 3.0.0 (Dec 7): iOS moves from CocoaPods to SPM; Wasm targets; Crashlytics no-op on JVM/JS/Wasm. [9] (not in final post)

## Opinions / interpretation (mine, labelled in post as "My take")
- "Pinned on CocoaPods means pinned on old Firebase": inference from [2][3].
- Inventory, migrate per dependency with iOS CI gate, review agent diffs.

## Not used
- Exact KMP version where SwiftPM import ships in stable 2.5.0: docs reference 2.5.0-RC2; post says "documented against the Kotlin 2.5 Gradle plugin" to avoid overclaiming.
- Community posts (dev.to "RIP CocoaPods") as sources.
