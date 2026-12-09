# Research: Google Play adaptive app quality requirements (April 2027)

Date: 2026-12-08 (America/Lima). Category: Android.

## Why this topic
Not covered in the last 30 days (memory/topics.md). Earlier Android drafts covered Android 18 beta 1,
Android 17 QPR2 memory budgets and ProfilingManager; none covered Play's adaptive quality enforcement.
The announcement is three weeks old, but it is a hard publishing gate with dates every Android team must plan for.

## Facts (from sources)
- Announced 2026-11-18 by Mekka Okereke, GM Google Play Apps [1].
- From April 2027, apps must meet the baseline Tier 3 (Adaptive ready) guidelines and publish foldable screenshots [1].
- Enforcement: "Apps that do not meet this quality bar will no longer be able to publish or update on Google Play, and may have reduced visibility on the store." Existing un-updated apps remain downloadable [1].
- Tier 3: fill the display without letterboxing or compatibility mode; preserve scroll position, text input and media playback across rotation, fold/unfold and resizing; support multi-window [1][2].
- Tier 3 test list also includes multi-resume (keep updating when unfocused, release camera/mic), camera preview and media projection orientation, external keyboard, basic mouse/trackpad, basic stylus and stylus text input [2].
- Test IDs include T-Config_Orientation, T-Config_State, T-Config_Combinations; emulators "Foldable (1:1 inner display)" and "Foldable (4:3 inner display)" [2].
- Tier 2: multi-pane layouts, no stretched UI, basic keyboard/mouse/trackpad/stylus; Tier 1: tabletop/book postures, camera continuity, interactive PiP, multi-instance [1].
- Screenshots: 3 foldable plus 2 phone screenshots from April 2027; upload already open in Play Console (Grow > Store presence > Store listings) since November 2026 [1].
- August 2027: new apps and updates must target API level 37 (Android 17), removing developer opt-outs for orientation and resizability restrictions on large screens [1][4].
- Tier 2/Tier 1 apps can apply for the Large Screen Badge and enhanced merchandising now [1].
- Games: at least 3 foldable screenshots from April 2027; Tier 3 large-screen baseline required from August 2027 [3][4].
- Over 580 million large-screen devices in use [1] (not used in the post).

## Opinions
- Post "My take": the rule mainly hurts apps relying on orientation/resizability locks; apps with saved-state handling and window-size-class layouts are mostly ready. Labelled as opinion.
- 9to5Google reader comment doubts strict enforcement (not used).
