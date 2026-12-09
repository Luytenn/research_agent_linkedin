# Research: Android 17 QPR2 (SDK 37.2) in AOSP: app memory budgets and self-broadcast change

Date: 2026-12-08 (America/Lima). Category: Android.

## Why this topic
Not covered in the last 30 days (memory/topics.md covers Android 18 beta 1, Compose 1.13, Kotlin 2.5, ProfilingManager).
QPR2 landed in AOSP on 2026-12-03 and adds runtime changes that apply to all apps regardless of targetSdk.

## Facts (sourced)
- Android 17 QPR2 (SDK 37.2) pushed to AOSP; no target-SDK behavior changes, but runtime changes for all apps: self-broadcast delivery, call-forwarding USSD, Quick Settings brightness override. [1]
- App Memory Budgets: `<memory-budget>` in `<application>` or `<processes>` with `android:maxMb` and `android:state` (foreground / perceptible / background); density scaling via `additionalMbPerDensity` or `additionalBytesPerDisplayPixel` (not both); apply to release builds only. Runtime: `MemoryBudgetManager` with `processCurrentUsageBytes`, `processBudgetBytes`, `setProcessBudgetBytes()`, `OnOverBudgetListener`. Exceeding a budget does not terminate the process; the OS reclaims cold pages and swaps inactive anonymous heap pages to zRAM. [1]
- `ApplicationExitInfo.REASON_MEMORY_LIMITER` (QPR2); on 37.0/37.1 such kills reported `REASON_OTHER` with "MemoryLimiter:AnonSwap". Also `REASON_ANOMALY`. [1][3]
- Self-broadcasts (all receivers in sending process): no importance raise, wait while cached process frozen, lost if process killed; applies regardless of targetSdkVersion; use WorkManager / AlarmManager / callbacks or Flows. [1][2]
- USSD call-forwarding codes via sendUssdRequest() with only CALL_PHONE now fail with USSD_ERROR_NOT_ALLOWED; migrate to ACTION_DIAL. [1][2]
- Runtime guard: check SDK_INT >= BAKLAVA before SDK_INT_FULL to avoid NoSuchFieldError on API 35 and lower. [1]
- Android 17 introduced per-app memory limits starting with Pixel; more OEMs over the following year on 4GB-16GB+ devices; enforcement: zRAM swapping then termination. Android vitals reports Memory Usage. [3]
- AOSP drop: first full platform source drop since Android 17 launch; expected last before Android 18 in Q2 2027. [4]

## Opinions
- "Memory budgets turn being a good citizen into a measurable contract" is the author's take, labelled as such.

## Sources
See sources.md.
