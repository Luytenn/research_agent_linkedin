# Research: Vulkan becomes the Android graphics standard (2026-12-09)

## Why this topic
Not covered in the last 30 days (memory/topics.md). The Android Developers Blog published a Vulkan
case-study post on 2026-12-02 with production numbers, and the Vulkan overview docs (updated
2026-10-08) state OpenGL ES is no longer under active feature development and that ANGLE will ship
as the GL system driver on more new devices. Android-scope, practical for engineers.

## Facts (from sources)
- [1] Author Dohyun Kim (Google Play), 2026-12-02. Vulkan moves validation to development time,
  reducing CPU use during draw calls; explicit memory/sync control reduces stutter.
- [1] Dragon Quest Walk (Square Enix), OpenGL ES 3 to Vulkan after eight years of live operation,
  Unity + vkQuality: battery use down 12% (24% to 21% per hour in automated testing); frames missing
  60 fps target 59% to 4%, measured with frame cap unlocked; z-fighting resolved.
- [1] Critical Strike CS (Vertigo Games), Unity URP: median frame time on Adreno 618 21.8 ms to 17.9 ms;
  render-thread CPU time down 33%; frames over 50 ms in first match down 82% from building PSOs before
  matches; day-1 retention +1.2 pp; sessions 6% longer; lag/stutter review mentions down ~40%.
- [1] ANGLE as "interim safety net"; manifest meta-data com.android.graphics.driver.prefer_angle.
- [2] "Vulkan is the primary low-level graphics API on Android, replacing OpenGL ES."
  "OpenGL ES is still supported on Android, but is no longer under active feature development."
- [2] Android 15+ includes ANGLE as an optional layer; plan to ship ANGLE as GL system driver on more
  new devices, "with the expectation that ultimately OpenGL ES will be available only through ANGLE",
  while continuing OpenGL ES support on all devices. Android 17+ manifest flag to prefer ANGLE.
- [2] Current Unity and Unreal choose Vulkan as default renderer on compatible devices. 85% of active
  devices support Vulkan. Android 10+ 64-bit devices support Vulkan 1.1.
- [3] VkQuality recommends OpenGL ES on Android 9 (API 28) or lower or without Vulkan 1.1; custom
  recommendation list loaded from internal storage first, then app assets (so it can be updated
  without a new build); compatible with Unity 2021+.

## Opinions / interpretation (ours)
- "The native driver path is shrinking" is our reading of the ANGLE roadmap in [2].
- Advice list in the post is our recommendation.
- Case-study numbers are studio-reported and published by Google, not independent benchmarks.

## Discrepancy noted
- [1] says Unity 2023+ for enabling Vulkan; [3] says Unity 2021 LTS or higher. Post avoids engine
  version numbers.
