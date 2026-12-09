# Research: Porter case study, production profiling with ProfilingManager

Date: 2026-12-08 (America/Lima). Category: Android.

## Why this topic
Not covered in the last 30 days (memory/topics.md). The Porter post was cited as a background source in the
Android 18 draft, but production profiling / ProfilingManager has not been a topic. New development: Android
Developers Blog case study published 2026-12-07. Other candidates checked: Android 17 QPR2 in AOSP (12-03),
Vulkan gaming post (12-02), Play adaptive quality standards (11-18); ProfilingManager has the most practical
value for Android engineers.

## Facts (with source)
- Porter: "one of India's largest digital goods transport agencies serving over a million driver-partners every month across 50+ cities as of November 2026". [1]
- Results from Android vitals, end of June vs beginning of September: P99 memory footprint -35.5%, user-perceived ANR rate -56.0%, overall ANR rate -28.4%, fatal OOM crashes/week -71.5%, excessive frozen frames -37.3%, slow cold starts -36.0%. Disclaimer: "based on internal benchmarks conducted by Porter". [1]
- Leak: "25 instances of MainActivity were alive simultaneously"; one-shot getCurrentLocation in suspendCancellableCoroutine with a token that "never requests cancellation"; fix: CancellationTokenSource + invokeOnCancellation { tokenSource.cancel() }. [1]
- Third-party SDK re-enqueued a worker with ExistingWorkPolicy.REPLACE and 0 s delay in a loop; one dump "over 625,000 objects created by two WorkManager workers, consuming nearly 65% of the Java heap". [1]
- Unoptimized looping 4.5 MB GIF in a WebView: median ~80% janky frames, ~850 ms Choreographer#doFrame stall. [1]
- System ANR trigger enabled, but "many of their ANRs came from device-level CPU starvation on low-end hardware", so app-driven captures added most value: JVM heap monitor polling every 10-15 s requests a heap dump above a threshold; UI-journey system traces via requestProfiling + SystemTraceRequestBuilder + CancellationSignal. [1]
- Uploads gzipped (3.5x-4x smaller) via WorkManager on unmetered Wi-Fi. [1]
- ProfilingManager collects system traces and Java heap dumps from production devices on Android 15 (API 35)+; profile types: system trace, Java heap dump, heap profile, stack sampling; AndroidX Core builders available. [2][4]
- Trigger-based profiles on Android 16 (API 36)+; triggers include TRIGGER_TYPE_ANR, TRIGGER_TYPE_APP_FULLY_DRAWN (36), COLD_START and OOM (37); background-trace triggers only collect if a background trace is running; subject to system rate limiting; "Registered triggers persist across app restarts and system reboots". [3]
- App-driven: androidx.core 1.15.0+ builders; cancel() stops and saves the recording. [4]

## Opinions
- Post's closing take (a sample of Android 15+ devices is enough to find leaks that affect every device) is the author's opinion.
