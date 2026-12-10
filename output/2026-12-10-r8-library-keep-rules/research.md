# Research: library keep rules and Play's DEX optimization threshold (2026-12-10)

## Why this topic
Android has not had a build/optimization post in memory; R8 and keep rules were never covered. Play's DEX optimization enforcement (Feb 15, 2027) is about two months away, and Google's Nov 17 guidance for library authors explains why apps can fail it through dependencies. Not covered in the last 30 days per memory/topics.md.

## Facts (with sources)
- From Feb 15, 2027, eligible apps and games must meet DEX code optimization thresholds; failing a requirement can affect visibility and publishing capabilities. [4]
- Minimum threshold 25% for "Optimization, Obfuscation, and Shrinking"; apps > 10 MB DEX, games > 50 MB DEX; below-threshold apps may see store visibility impact from February 2027. [3]
- Vitals reports the metric for all apps but alerts only for apps/games over the size gate (at least 10 MB / 50 MB uncompressed DEX). [2]
- With latest patch of AGP 8.10+ percentages come from r8.json; R8 before 8.10.33/8.11.23/8.12.19/8.13.4 can overflow r8.json stats for large apps, then vitals falls back to heuristics for obfuscation; fix by upgrading AGP (8.11.2+, 8.12.3+, 8.13.0+, 9.0.0+). [2]
- `android analyze <app>.aab` gives figures matching vitals; R8 Configuration Analyzer scores keep rules before optimization, so it can differ; `android analyze <library>.aar` inspects one library. [2]
- R8 "can only optimize an app within the parameters it's given, which includes the keep rules bundled by the libraries". [1]
- Anti-pattern `-keep public class com.google.android.gms.** { *; }` supersedes narrower rules and can subsume downstream consumer rules. [1]
- Recommendations: codegen over reflection (serialization, DI; Hilt), keep only the reflection entry point, rules for all JNI classes, conditional keep rules for ad mediation adapters, ship consumer rules not documentation, avoid keepnames (Crashlytics, Play Console, Logcat deobfuscate), upload mapping to SDK Console, Jetpack Keep annotations (alpha). [1]
- androidx.annotation.keep:keep 1.0.0-alpha01 released 2026-10-12, first release, no feature notes. [5]
- R8 keep-annotation guide: @UsesReflection, @UsedByReflection/@UsedByNative, @KeepForApi, conditional preconditions. [6, context]

## Opinions / framing (ours)
- "Worth trying, not yet a migration target" for keep annotations (alpha).
- "Classic offender" framing of the GMS rule.

## Not used
- Third-party write-ups (dev.to, Medium, ideaxecution) with measured R8 on/off numbers: not primary, not needed.
- Aug 26, 2026 Play announcement itself was not fetched; date taken from [4].
