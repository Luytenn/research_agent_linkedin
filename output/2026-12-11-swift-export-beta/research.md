# Research: Kotlin Swift export goes Beta (2026-12-11)

## Why this topic
Swift export Beta got its own JetBrains post on 2026-12-09. The 2026-12-08 Kotlin 2.5.0 draft only mentioned it in passing, so a dedicated post on what changes for iOS consumers of KMP code is new coverage. Not covered in the last 30 days per memory/topics.md.

## Facts (from sources)
- Swift export generates a Swift API from KMP shared code without an Objective-C layer; Beta from Kotlin 2.5.0 (JetBrains blog, 2026-12-09, Ekaterina Petrova). Blog: "Beta means that Swift export is ready for real projects, including production apps."
- Supported: Swift types and optionals; each exported Gradle project as its own Swift module; suspend via `try await`, flows as typed `AsyncSequence`, cancellation via Swift task cancellation; exhaustive `switch` over sealed types via `sealedType()`; Kotlin enums as Swift enums; implementing Kotlin interfaces / subclassing open classes in Swift; Foundation/UIKit types; direct Xcode integration or generated Swift package.
- Requirements: Kotlin 2.5.0+, Gradle 8.14+, AGP 8.8.2+ with Android target, Xcode 16+ with ENABLE_USER_SCRIPT_SANDBOXING=NO, iOS/tvOS 18.0, macOS 15.0, watchOS 11.0; build fails with lower deployment target. CocoaPods not supported.
- Limitations (blog): generics erased (Flow and read-only List/Set/Map keep element types); subclassing generic Kotlin class / implementing generic interface in Swift crashes at runtime; classes implementing List not exported as arrays; enum implementing sealed interface does not compile; nested type named `Type` does not compile (rename with @ObjCName); SwiftPM import + Swift package generation planned for 2.5.20.
- Migration guide: `binaries.framework {}` -> `export { swift {} }`; `moduleName`, `rootPackage`, `xcodeIntegration`, `swiftPackageIntegration()`; remove SKIE; KMP-NativeCoroutines compatibility mode during migration; `doInit()` -> `init()`, `KotlinInt(value:)` -> `Int32`, objects -> `.shared`, no completion-handler variants, StateFlow current value via `value`; mutable collection types not supported; Swift export and ObjC interop can coexist in one Gradle module but must not be linked into one Xcode target (two Kotlin runtimes); migrate Apple targets one at a time.
- Docs: Swift export can be called only from Swift; keep ObjC interop if you need deployment targets below iOS 18.

## Opinions
- ProAndroidDev (Ravi Rawal, 2026-11-21, written against 2.4.x/2.5.0-RC): Swift export is "an API improvement, not an architecture replacement"; biggest mistake is treating it as a build configuration change; test Flow cancellation/completion/error semantics; pilot on a representative module.
- Post's own view: design a non-generic, read-only boundary before migrating.

## Dropped
- Sample repo claim that the DSL is still @ExperimentalSwiftExportDsl: only a stale cached copy (2026-11-01), not verified for 2.5.0.
