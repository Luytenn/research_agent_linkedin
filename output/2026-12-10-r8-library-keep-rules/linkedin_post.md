Your Android app can miss Google Play's new code optimization bar because of a keep rule you never wrote.

From February 15, 2027, eligible apps and games must meet Play's DEX code optimization thresholds. Android vitals sets the minimum at 25% for optimization, obfuscation and shrinking, which applies to apps with more than 10 MB of DEX code and games with more than 50 MB. Apps below it may see store visibility impact.

The catch: R8 can only optimize within the rules it is given, and that includes the consumer keep rules bundled inside every library you depend on. Google's guidance for library authors (Nov 17) names the classic offender:

-keep public class com.google.android.gms.** { *; }

One package-wide rule like that can override narrower rules from the app or other libraries.

What Google asks library authors to do instead:
- Prefer code generation over reflection for serialization and DI (Hilt is the example).
- When you reflect, keep only the entry point, and let R8 handle the rest.
- Use conditional keep rules for optional pieces such as ad mediation adapters, so code stays only if the app includes the matching adapter.
- Ship rules as consumer rules, not as copy-paste instructions in your README.
- Drop keepnames as a debugging aid. Crashlytics, Play Console and Android Studio's Logcat already deobfuscate stack traces with your mapping file.

For app teams, the practical move is to measure before February:
- Run android analyze on your .aab. Google says it matches Android vitals. The R8 Configuration Analyzer helps trace keep rules, but scores them before optimization, so its numbers can differ.
- Run android analyze on a suspect .aar to see what a single library keeps.
- Use the latest AGP patch release. Older R8 builds can overflow the r8.json statistics on large apps, and vitals then falls back to heuristics for obfuscation.

Longer term, Jetpack Keep annotations (androidx.annotation.keep, alpha since October) put keep intent next to the reflective code. Worth trying, not yet a migration target.

Have you audited the rules your dependencies ship, or only your own proguard-rules.pro?

#AndroidDev #R8 #Kotlin #GooglePlay #AppPerformance #MobileEngineering

Sources:
1. Ship smarter keep rules: How library providers can unblock app-level DEX code optimization (Android Developers Blog, 2026-11-17): https://developer.android.com/blog/posts/ship-smarter-keep-rules-unblock-dex-optimization
2. DEX code optimization, Android vitals (Android Developers, updated 2026-12-01): https://developer.android.com/google/play/vitals/code-optimization
3. Android vitals bad behavior thresholds (Android Developers, updated 2026-10-19): https://developer.android.com/google/play/vitals
4. Play Console technical quality requirements (Play Console Help): https://support.google.com/googleplay/android-developer/answer/17492799
5. AndroidX Annotation Keep release notes (2026-10-12): https://developer.android.com/jetpack/androidx/releases/annotation-keep
