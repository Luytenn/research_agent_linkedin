Android 18 beta 1 is out, and it already contains app-breaking changes. Most of them won't show up in a quick smoke test.

Check these now:
- Implicit URI grants: once your app targets API 38, the system stops adding them. Beta 1 doesn't enforce this yet, so run StrictMode's detectImplicitUriPermissionGrant() to find the intents that depend on it.
- synchronized on value-based classes such as Integer is no longer allowed across apps on Android 18. Swap those lock objects for a plain Any().
- MessageQueue is lock-free for every app. Reflection on its private mMessages field will return null.
- Sealed-class rules are checked when the class loads. A broken hierarchy fails with a VerifyError instead of surfacing later.
- PackageManager.addPermission and its variants are deprecated. Declare permissions in the manifest.

Background services in processes with no visible UI now get per-process soft memory limits. Crossing one won't kill your app by itself, but it's a good reason to profile background work. Porter reports that ProfilingManager cut user-perceived ANRs by 56% and P99 memory footprint by 35.5%. Those are their internal numbers, so treat them as a direction and measure your own app.

Also on the calendar: developer verification goes global in January 2027 across seven distributors, including Google Play, Galaxy Store and Xiaomi. Google says registration takes less than ten minutes. If you ship outside Play, register before the rollout.

My advice: run the StrictMode check and the reflection audit this week, not after Platform Stability in February.

Which of these will your team hit first?

#Android #AndroidDev #Kotlin #MobileDev #Android18

Sources:
1. The first beta of Android 18 (Dec 4, 2026): https://developer.android.com/blog/posts/the-first-beta-of-android-18
2. Expanding Android developer verification in 2027 (Nov 19, 2026): https://developer.android.com/blog/posts/android-developer-verification-2027
3. How Porter cut user-perceived ANRs by 56% and memory use by 35% with ProfilingManager (Dec 7, 2026): https://developer.android.com/blog/posts/porter-cut-anrs-memory-use-profiling-manager
