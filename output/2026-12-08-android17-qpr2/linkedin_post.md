Android 17 QPR2 lets your app tell the OS how much memory it should be using. That is a bigger shift than the "no behavior changes" label suggests.

Google pushed Android 17 QPR2 (SDK 37.2) to AOSP on December 3. There are no target-SDK behavior changes, but a few runtime changes hit every app, whatever its targetSdk.

The headline API is App Memory Budgets. In the manifest you declare soft working-set targets with <memory-budget> elements: android:maxMb per process state (foreground, perceptible, background), optionally scaled by display density. At runtime, MemoryBudgetManager exposes current usage and budget, and an OnOverBudgetListener tells you when you cross the line.

Going over a budget does not kill the process. The OS reclaims cold pages instead, including swapping inactive heap pages to zRAM. That pairs with the per-app Memory Limiter that started with Android 17, which slows apps down with zRAM swapping and can terminate them if usage keeps growing. QPR2 also gives those kills a proper exit reason: ApplicationExitInfo.REASON_MEMORY_LIMITER, instead of REASON_OTHER with "MemoryLimiter:AnonSwap" in the description.

The change most likely to surprise you: self-broadcasts. If every receiver of a sendBroadcast() runs in the sending process, the broadcast no longer raises process importance, waits while a cached process is frozen, and is lost if the process is killed. Google is explicit that self-broadcasts are not a timer or keep-alive mechanism.

What I would do this sprint:
- Grep for sendBroadcast() calls your own process receives, and move them to WorkManager, AlarmManager, or a plain Flow/callback.
- Add REASON_MEMORY_LIMITER to your ApplicationExitInfo reporting, guarded by an SDK_INT_FULL check behind SDK_INT >= BAKLAVA.
- Measure real working set per process state before declaring budgets, and apply them to release builds only, as Google recommends.

My take: memory budgets turn "be a good citizen" into a contract you can measure. Teams that already watch Android vitals memory metrics will find the numbers easy to pick.

Will you declare budgets right away, or wait until OEMs roll out the Memory Limiter more widely?

#AndroidDev #Android17 #AndroidPerformance #Kotlin #MobileEngineering

Sources:
1. Android 17 QPR2 is live in AOSP, Android Developers Blog (2026-12-03): https://developer.android.com/blog/posts/android-17-qpr-2-is-live-in-aosp
2. Android 17 QPR2 release notes, Android Developers: https://developer.android.com/about/versions/17/qpr2/release-notes
3. Preparing your app for broader memory limits, Android Developers Blog (2026-08-19): https://developer.android.com/blog/posts/preparing-your-app-for-broader-memory-limits
4. Google publishes Android 17 QPR2 source to AOSP, Android Authority (2026-12-04): https://androidauthority.com/android-17-qpr2-aosp-source-code-3742851
