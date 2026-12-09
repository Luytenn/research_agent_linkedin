In April 2027, an Android app that letterboxes on a foldable can lose the ability to ship updates on Google Play.

On November 18, Google Play announced adaptive app quality requirements. From April 2027, new apps and updates must meet the baseline "Tier 3: Adaptive ready" guidelines and include foldable screenshots in the store listing. Apps that miss the bar "will no longer be able to publish or update on Google Play, and may have reduced visibility on the store." Existing apps that are not updated stay downloadable.

Tier 3 is not about fancy two-pane layouts. It is the basics, now enforced:
• Fill the window. No letterboxing, no compatibility mode, in portrait, landscape, split-screen or unfolded.
• Keep state through rotation, fold/unfold and resizing: scroll position, typed text, media playback.
• Work in multi-window, keep updating when not focused, and give the camera or mic back when another app takes focus.
The Tier 3 checklist also covers camera preview orientation, external keyboard, basic mouse/trackpad and stylus input.

Two more dates matter. In August 2027, new apps and updates must target API level 37 (Android 17), which removes the developer opt-outs for orientation and resizability restrictions on large screens. Games get their own track: foldable screenshots in April 2027 and Tier 3 for large screens in August 2027.

My take: this mostly punishes apps that hide behind screenOrientation="portrait" and resizeableActivity="false". If your screens survive process death with saved state and your layouts react to window size classes instead of device type, you are most of the way there. If you rely on the activity being destroyed and rebuilt to "reset" a screen, you have work to do.

A practical plan for the next sprint:
1. Run the T-Config_State and T-Config_Combinations tests on the 1:1 and 4:3 foldable emulators.
2. Find every manifest orientation and resizability lock and plan its removal before you target API 37.
3. Capture the 3 foldable screenshots now; Play Console already accepts them.

Which screen in your app breaks first when you unfold the device mid-scroll?

#AndroidDev #JetpackCompose #Foldables #AdaptiveUI #GooglePlay

Sources:
1. Elevating apps: New adaptive quality standards on Google Play, Android Developers Blog (2026-11-18): https://developer.android.com/blog/posts/google-play-adaptive-quality-standards
2. Tier 3: Adaptive ready, Android Developers: https://developer.android.com/docs/quality-guidelines/adaptive-app-quality/tier-3
3. Elevating games: New large screens and foldables quality standards on Google Play, Android Developers Blog (2026-11-18): https://developer.android.com/blog/posts/elevating-game-quality-foldables-large-screens-google-play
4. Google Play wants Android apps to nail foldable basics by April 2027, 9to5Google (2026-11-18): https://9to5google.com/2026/11/18/android-foldable-apps-google-play/
