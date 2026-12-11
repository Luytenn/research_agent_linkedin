Kotlin Multiplatform just dropped the Objective-C middleman for iOS, but only if your app can require iOS 18.

On December 9, JetBrains moved Swift export to Beta with Kotlin 2.5.0. Instead of compiling shared code into an Objective-C framework that Swift then imports, the compiler generates a real Swift API. JetBrains says Beta means it is ready for real projects, including production apps.

What changes for the iOS developers calling your shared code:
- Suspending functions are called with try await, and Swift task cancellation cancels the coroutine.
- Flows arrive as typed AsyncSequence values, and a StateFlow exposes its current value.
- Sealed classes get a sealedType() function for an exhaustive switch, and Kotlin enums become Swift enums.
- Each exported Gradle project becomes its own Swift module.
- No more KotlinInt boxes, doInit(), or completion-handler variants.

That covers much of what teams added SKIE or KMP-NativeCoroutines for, and the migration guide says to remove SKIE.

The constraints are where the planning happens:
- Deployment target iOS 18.0 or later (macOS 15, tvOS 18, watchOS 11). The build fails below that.
- Xcode 16 or later. CocoaPods integration is not supported, so move to a Swift package or direct integration first.
- Generics are erased, so Swift code needs casts. Flow and read-only List, Set and Map keep their element types. Use read-only collections at the boundary: the guide says mutable collection types are not supported.
- Subclassing a generic Kotlin class from Swift crashes at runtime in this release.
- Swift export and Objective-C interop can live in the same Gradle module, but never link both into one Xcode target: that embeds two Kotlin runtimes.

My takeaway as an Android engineer: Swift export is an API design problem, not a Gradle flag. If your shared module exposes generic wrappers like Result<T> or MutableList, your iOS colleagues get casts. Audit the public surface of your shared module now, prefer small non-generic types at the boundary, pilot one module, and migrate Apple targets one at a time.

Is your KMP app ready for an iOS 18 minimum, or is that the blocker?

#Kotlin #KotlinMultiplatform #Swift #iOSDev #AndroidDev #MobileDevelopment

Sources:
1. Swift Export Goes Beta: A Swift API for Your Shared Kotlin Code (JetBrains Kotlin Blog, 2026-12-09): https://blog.jetbrains.com/kotlin/2026/12/swift-export-goes-beta/
2. Interoperability with Swift using Swift export (Kotlin docs): https://kotlinlang.org/docs/native-swift-export.html
3. Migrate to Swift export (Kotlin docs): https://kotlinlang.org/docs/native-swift-export-migration-guide.html
4. Swift Export in Kotlin Multiplatform: What Changes at the Swift Boundary (ProAndroidDev, 2026-11-21): https://proandroiddev.com/kotlin-swift-export-multiplatform-9ffb4dccc23a
