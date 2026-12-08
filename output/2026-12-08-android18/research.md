# Research: Android 18 beta 1, behavior changes to check now

Date: 2026-12-08 (America/Lima)
Category: Android
Run type: manual extra draft requested by Juan (third draft for 2026-12-08, separate folder)

## Why this topic
Android 18 beta 1 landed on 4 Dec 2026 with app-breaking behavior changes. Developer verification goes global in January 2027. Neither is in memory/topics.md yet.

## Facts (verified against sources)
- Android 18 (API 38) beta 1 published 4 Dec 2026. Biweekly beta cycle. Platform Stability targeted for February. Q2 is the only quarterly release with planned app-breaking changes. [1]
- Implicit URI grants: the system no longer adds them when the sending app targets API 38+. Beta 1 does not enforce this yet. StrictMode detectImplicitUriPermissionGrant() finds affected intents. [1]
- ART rejects classes that break sealed-class rules at load time with VerifyError. [1]
- ART no longer allows synchronized on value-based class instances across apps on Android 18. [1]
- MessageQueue is lock-free for every app regardless of targetSdkVersion. Reflection on mMessages returns null on Android 18. [1]
- PackageManager.addPermission, addPermissionAsync and removePermission are deprecated. [1]
- Per-process soft memory limits apply to background services in processes with no visible UI. Crossing one does not terminate the app on its own. [1]
- Developer verification: protections live since 30 Sep 2026 in Brazil, Indonesia, Singapore, Thailand. Global rollout begins January 2027 with seven distributors (Google Play, Galaxy Store, Honor, Oppo, Xiaomi, Transsion, Vivo). Google says registration takes less than ten minutes. [2]
- Porter used ProfilingManager and reports 56% fewer user-perceived ANRs and 35.5% lower P99 memory footprint. These are internal benchmark results per the page. [3]

## Opinions (labelled as ours in the post)
- Run the StrictMode check and a reflection audit now, not after February.
- Treat verification as a release item if you distribute outside Play.

## Open questions
- Exact enforcement date of the implicit URI grant change beyond beta 1 is not stated.
