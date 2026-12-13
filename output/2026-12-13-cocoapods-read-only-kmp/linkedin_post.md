Since December 2, CocoaPods trunk accepts no new pods or versions. If your Kotlin Multiplatform iOS build still runs through the cocoapods {} block, your dependencies have stopped moving.

The CocoaPods maintainers switched the central Specs repo to read-only, as planned since late 2024. Pushing a new podspec is now rejected. Existing pods stay installable, so nothing breaks today. You just stop receiving updates that ship through trunk.

The big vendors had already left. Firebase 12 was the last major version published to CocoaPods; Firebase Apple SDK 13.0.0 (October 7) ships only through Swift Package Manager and binary distributions. Google Mobile Ads did the same. "Pinned on CocoaPods" now means "pinned on old Firebase", without the 13.x crash and security fixes.

For KMP teams this is a Gradle change, not only an Xcode one. JetBrains' answer is SwiftPM import: a swiftPMDependencies {} block inside kotlin {} that pulls Swift packages and exposes their Objective-C APIs to Kotlin. It is Alpha, documented against the Kotlin 2.5 Gradle plugin, with known gaps: exporting a module that uses it as a Swift package is not supported yet, and dynamic frameworks can hit linker errors (the docs suggest isStatic = true).

The documented path has three steps: add the Swift packages next to the existing cocoapods {} block, switch Xcode to direct integration, then remove the pod integration and the plugin. JetBrains also ships an agent skill (kotlin-tooling-cocoapods-spm-migration) that automates the edit, with the usual warning to review every change and test the app.

My take for Android-first teams that own the shared module:
- Inventory every pod in cocoapods {} and check it publishes a Swift package.
- Migrate on a branch, one dependency at a time, gated by an iOS CI build.
- If an agent does the edit, the review is the job: diff Gradle files, imports and the Xcode project.

Is your shared module still on cocoapods {}, and what is blocking the switch?

#KotlinMultiplatform #Kotlin #iOSDev #SwiftPM #Firebase

Sources:
1. CocoaPods blog, Specs Repo read-only plan: https://blog.cocoapods.org/CocoaPods-Specs-Repo/
2. Firebase Apple SDK release notes: https://firebase.google.com/support/release-notes/ios
3. Firebase, CocoaPods deprecation: https://firebase.google.com/docs/ios/cocoapods-deprecation
4. Google Ads Developer Blog, Nov 6: https://developers.google.com/ads/blog/posts/2026/11/prepare-for-cocoapods-read-only-mode
5. Kotlin docs, SwiftPM import: https://kotlinlang.org/docs/multiplatform/multiplatform-spm-import.html
6. Kotlin docs, CocoaPods to SwiftPM: https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration.html
7. Kotlin docs, migrate with an AI skill: https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration-ai.html
