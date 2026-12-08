Jetpack Compose 1.13 is stable, and two changes in it should shape how you structure layouts this quarter.

FlexBox is now stable, and Google says it supersedes FlowRow and FlowColumn. If you use Flow layouts with per-line item limits, FlexBox's maxItemsInEachLine is the new place for that logic.

Compose is also officially deprecating ConstraintLayout and MotionLayout in the constraintlayout-compose artifact. If your screens depend on them, plan the migration now instead of building new screens on top.

The rest of the release:
- Material 3 1.5.0 is stable. Slider and RangeSlider move to SliderState, and TimePickers and expressive ToggleButtons arrive.
- LazyLayoutCacheWindow is stable, bringing window-based prefetching to all primary lazy collections.
- Material 2 is deprecated and no longer actively maintained.
- computedStateOf is introduced as a lightweight alternative to derivedStateOf.

One behavior change to check: Modifier.onFocusedBoundsChanged has no effect in 1.13. Use FocusTargetModifierNode.getFocusedRect() instead.

Google reports that 1.13 matches 1.12.1 on baseline startup and scrolling benchmarks, with a 0% jank rate on a Pixel 6. That's their internal result, so measure your own screens before you quote it.

Upgrading requires Kotlin 2.2 or newer and compileSdk 37.1. Android 18 is already in beta, targeting Platform Stability in February, so expect these build requirements to keep moving quickly.

Which of these will you adopt first?

#JetpackCompose #Kotlin #AndroidDev #Android #Material3

Sources:
1. What's new in the Jetpack Compose November '26 release (Nov 18, 2026): https://developer.android.com/blog/posts/jetpack-compose-november-2026-release
2. The first beta of Android 18 (Dec 4, 2026): https://developer.android.com/blog/posts/the-first-beta-of-android-18
