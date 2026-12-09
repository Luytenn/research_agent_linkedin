One uncancelled location request kept 25 copies of an Activity alive. A production heap dump found it, not a lab repro.

On December 7, the Android team published a case study from Porter, an Indian goods transport platform whose Android app serves over a million driver-partners a month. Porter used ProfilingManager to collect heap dumps and system traces from real devices. Between late June and early September, Android vitals showed user-perceived ANRs down 56%, fatal OOM crashes per week down 71.5% and P99 memory footprint down 35.5%. Porter notes these are its own measurements.

None of the three root causes is exotic. They only showed up on real devices under real usage:

• Leaks from cancellation. A one-shot getCurrentLocation call inside suspendCancellableCoroutine used a token that never requested cancellation, so finished screens stayed referenced. The fix: a real CancellationTokenSource, cancelled from invokeOnCancellation.
• A third-party SDK re-enqueuing a WorkManager worker with REPLACE and zero delay, in a loop. One dump held over 625,000 objects from two workers, nearly 65% of the Java heap.
• A 4.5 MB looping GIF in a WebView campaign flow, behind a median of ~80% janky frames and an ~850 ms frame stall.

How the API fits together: app-driven profiling (system traces, Java heap dumps, heap profiles, stack sampling) needs Android 15, API 35, and the AndroidX Core builders wrap it. Trigger-based capture arrived in Android 16: register for events such as ANR or app fully drawn, and the system saves the background trace leading up to it, when one is running. Everything is rate limited by the system, and triggers persist across restarts.

Porter found system ANR triggers alone were not enough, because many ANRs came from CPU starvation on low-end phones. The extra value came from app-driven captures: a heap monitor that requests a dump when usage stays above a threshold, and traces scoped to specific UI journeys. Uploads were gzipped and sent over unmetered Wi-Fi only.

My take: a low minSdk is no excuse. A sample of Android 15+ devices is enough to find a leak that hits every device.

Is anyone here already shipping field heap dumps, or still relying on LeakCanary in debug builds?

#AndroidDev #Kotlin #AndroidPerformance #MobileEngineering #SoftwareEngineering

Sources:
1. How Porter cut user-perceived ANRs by 56% and memory use by 35% with ProfilingManager, Android Developers Blog (2026-12-07): https://developer.android.com/blog/posts/porter-cut-anrs-memory-use-profiling-manager
2. ProfilingManager overview, Android Developers: https://developer.android.com/topic/performance/tracing/profiling-manager/overview
3. Trigger-based profiling, Android Developers: https://developer.android.com/topic/performance/tracing/profiling-manager/trigger-based-capture
4. App-driven profiling, Android Developers: https://developer.android.com/topic/performance/tracing/profiling-manager/how-to-capture
