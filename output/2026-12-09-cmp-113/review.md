# Review (2026-12-09, Compose Multiplatform 1.13.0)

## Fact check (fact-checker method)
| Claim | Source | Verdict |
|-------|--------|---------|
| CMP 1.13.0 shipped December 1 | [2][4][5] | supported |
| Built on Jetpack Compose 1.13; FlexBox, Grid, LazyLayoutCacheWindow stable; state-based BasicTextField | [1][2][3][4] | supported |
| Value-based BasicTextField deprecated in favour of TextFieldState | [3] | supported (Android release) |
| iOS save/autofill with TextField + SecureTextField on rememberTextFieldState(), both fields on screen | [1] | supported |
| Partial in 1.13.0 due to known issue, full support in 1.13.1 | [1] | supported (quoted) |
| Content-based sizing in SwiftUI/UIKit from available space | [1][2] | supported |
| ComposeUIView()/ComposeUIViewConfiguration stable, no opt-in | [1] | supported |
| ComposeViewport browser window insets (safe areas, cutouts, keyboard) | [1] | supported |
| WebGLRenderTarget experimental, WebGL/three.js | [1][2] | supported |
| skiko.wasm 8.6 MB to 7.4 MB | [1] | supported |
| aot { mode = AotMode.AotPrebuild }; M1 Ultra cold 2017 -> 424 ms (4.8x); Windows about 2x | [1] (4.8x also [2][5]) | supported (Windows 2.1x cold / 2.0x warm) |
No number without a source. minSdk claim dropped (sources contradict).

## Checklist
- Factual accuracy: pass
- Originality: pass (own angle linking Android TextFieldState migration to iOS autofill; no copied text)
- Writing: pass (hook first line, short paragraphs, 3 bullets, question, 6 hashtags, 2649 characters)
- Relevance: pass (Kotlin/Compose, KMP, Android teams)
- Image quality: pass (1920x1080; headline, subtitle, chips and footer readable, nothing clipped)
- Sources: pass (four primary JetBrains/Google pages, one secondary for corroboration; JetBrains blog read via its feed because the page returned a client error)

## Facebook publish
Attempted once at 2026-12-09 09:19 (America/Lima): exit 1, Graph API OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
