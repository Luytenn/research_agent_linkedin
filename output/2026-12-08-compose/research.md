# Research: Jetpack Compose November '26 release (1.13)

Date: 2026-12-08 (America/Lima)
Category: Kotlin/Compose
Run type: manual extra draft requested by Juan (second draft for 2026-12-08, separate folder)

## Why this topic
Stable release published 18 Nov 2026 with layout and API changes that affect production code.
No Compose topic in memory/topics.md yet, so it satisfies the Kotlin/Compose category.

## Facts (verified against sources)
- Compose November '26 is stable, version 1.13 across core modules. Upgrade via compose-bom:2026.11.01. Requires Kotlin 2.2+ and compileSdk 37.1. [1]
- FlexBox and Grid graduate to stable. FlexBox adds maxItemsInEachLine and supersedes FlowRow and FlowColumn. [1]
- Material 3 1.5.0 is stable. Slider and RangeSlider move to SliderState. Material 2 is deprecated and no longer actively maintained. [1]
- LazyLayoutCacheWindow is stable across primary lazy collections. [1]
- ConstraintLayout and MotionLayout in Compose (constraintlayout-compose) are officially deprecated. [1]
- computedStateOf is described as a lightweight alternative to derivedStateOf. [1]
- Modifier.onFocusedBoundsChanged has no effect in 1.13; use FocusTargetModifierNode.getFocusedRect(). [1]
- Styles API remains experimental in 1.13. [1]
- Google reports 1.13 matches 1.12.1 on baseline startup and scrolling benchmarks with a 0% jank rate on Pixel 6. This is Google's own benchmark. [1]
- Android 18 is in beta (first beta 4 Dec 2026, API level 38), with Platform Stability targeted for February. [2]

## Opinions (labelled as ours in the post)
- Teams still on FlowRow or ConstraintLayout should plan migration now rather than building new screens on deprecated APIs.
- Measure your own screens before quoting Google's benchmark.

## Open questions
- Whether the Compose Styles API will stabilise in the next release. Not stated in the sources.
