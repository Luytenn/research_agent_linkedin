Compose Multiplatform 1.13 makes one Android migration pay off twice: the state-based text field you move to on Android is the same one that lets iOS save and autofill passwords.

JetBrains shipped Compose Multiplatform 1.13.0 on December 1. It is built on Jetpack Compose 1.13, so the November Android changes come along: FlexBox, Grid and LazyLayoutCacheWindow are stable, and the value-based BasicTextField is deprecated in favour of TextFieldState.

On iOS, a TextField and a SecureTextField backed by rememberTextFieldState() can now trigger the native "save password" and autofill prompts, as long as both fields stay on screen so iOS recognises a login form. One caveat: JetBrains says the feature is only partially available in 1.13.0 because of a known issue, with full support in 1.13.1.

iOS also gets content-based sizing. A Compose view embedded in SwiftUI or UIKit can report a preferred size from the space it is given, so a native container can fit wrapping text instead of you hardcoding a height. ComposeUIView() and ComposeUIViewConfiguration are now stable, so no more opt-in.

On the web, ComposeViewport can now honour browser window insets (safe areas, display cutouts, the on-screen keyboard), and a new experimental WebGLRenderTarget draws WebGL or three.js content into Compose UI. The skiko.wasm runtime shrinks from 8.6 MB to 7.4 MB.

On desktop, an aot { mode = AotMode.AotPrebuild } block enables AOT caching. In JetBrains' small demo app on an M1 Ultra, cold start went from 2017 ms to 424 ms (4.8x); on Windows the gain was about 2x. Their numbers, one demo app, so measure your own.

What I would do this sprint:
- Move shared login and form screens to TextFieldState now, then pick up 1.13.1 for full iOS autofill.
- Replace fixed-height Compose islands in SwiftUI or UIKit with content-based sizing.
- If you ship a desktop app, try AotPrebuild and time cold start yourself.

Which of these lands first in your KMP codebase?

#ComposeMultiplatform #Kotlin #KMP #JetpackCompose #AndroidDev #iOSDev

Sources:
1. What's new in Compose Multiplatform 1.13.0 (Kotlin docs): https://kotlinlang.org/docs/multiplatform/whats-new-compose-113.html
2. Compose Multiplatform 1.13.0 Released (JetBrains Kotlin Blog, 2026-12-01): https://blog.jetbrains.com/kotlin/2026/12/compose-multiplatform-1-13-0/
3. What's new in the Jetpack Compose November '26 release (Android Developers Blog, 2026-11-18): https://developer.android.com/blog/posts/jetpack-compose-november-2026-release
4. Compose Multiplatform compatibility and versions (Kotlin docs): https://kotlinlang.org/docs/multiplatform/compose-compatibility-and-versioning.html
