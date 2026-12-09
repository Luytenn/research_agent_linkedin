# Research (2026-12-09, Compose Multiplatform 1.13.0)

## Topic selection
Not covered in the last 30 days per memory/topics.md. Jetpack Compose 1.13 (Android) was covered on 2026-12-08, but Compose Multiplatform 1.13.0 (Dec 1) is a separate JetBrains release whose news is iOS, web and desktop, not Android. Angle: the Android-side TextFieldState migration is what unlocks iOS password autofill in shared code.

## Facts (from sources)
- Compose Multiplatform 1.13.0 released 2026-12-01 (JetBrains Kotlin Blog, Elvira Mustafina) [2]; maps to Jetpack Compose 1.13.0, Material3 1.5.0, Lifecycle 2.11.0, Navigation 2.10.0, Navigation3 1.2.0 [1][4].
- Carries Jetpack Compose 1.13: state-based BasicTextField, stable FlexBox, Grid, LazyLayoutCacheWindow [2]; value-based BasicTextField and M2 TextField deprecated, Compose BOM 2026.11.01 needs Kotlin 2.2 and compileSdk 37.1 (Android) [3].
- iOS content-based sizing: Compose views report preferred size from available space; default PreferredSizeReportingStrategy.SizeThatFits; SwiftUI on iOS < 16 use IntrinsicContentSize [1].
- iOS password saving and autofill with TextField(state=...) + SecureTextField(state=...); keep both fields on screen; "only partially available in Compose Multiplatform 1.13.0. Full support is coming in Compose Multiplatform 1.13.1" [1].
- Stable (no opt-in): ComposeUIView()/ComposeUIViewConfiguration (iOS), ComposeViewport/ComposeViewportConfiguration and preload (web) [1].
- Web: enableBrowserWindowInsets (safe areas, cutouts, IME; needs viewport-fit=cover); experimental WebGLRenderTarget (WebGL, three.js); configurable font fallback URL; skiko.wasm 8.6 MB -> 7.4 MB [1].
- Desktop: AppCDS and AOT caching, aot { mode = AotMode.AotPrebuild }; JBR 25 recommended; demo app: macOS M1 Ultra cold 2017 -> 424 ms (4.8x), warm 936 -> 437 ms (2.1x); Windows Dell Precision 5690 cold 1356 -> 650 ms (2.1x), warm 1330 -> 656 ms (2.0x); "results vary" [1]. Synchronous live resize flags for Metal/DirectX; packaging strips non-target binaries and bundled JRE fonts (stripJreFonts) [1].

## Opinions / interpretation (mine)
- Migrating shared forms to TextFieldState is now doubly worth it (Android deprecation + iOS autofill).
- 4.8x is a best case on one demo app; teams should measure.

## Dropped
- Minimum Android SDK: GitHub pre-release notes (alpha01) say minSdk raised to 24, compatibility page still lists Android 5.0 (API 21). Contradiction, not used.
- Experimental iOS password autofill label from the rc01 social post: final docs describe it as partial, not experimental; used docs wording.
