Android Studio Rabbit 3 can now migrate an XML screen to Compose for you, and it is designed to tell you when the result does not match instead of calling it done.

Google shipped "Views to Compose migration" on December 9. It runs on whichever coding agent you use in Android Studio (Antigravity, Claude, Codex or another). Right-click a layout and choose Migrate to Compose, or run Code > Migrate Project to Compose for a prioritized roadmap first.

It is more careful than "convert this file":
- The agent analyzes state, interactions, custom drawing and animations, writes a plan, and is designed to wait for your approval before it touches code.
- It converts the layout, maps XML themes and styles to your Compose theme (it can reuse an existing one), and wires the result into the Activity, Fragment, RecyclerView adapter or custom View around it.
- It compares before and after screenshots, using your screenshot tests or one it writes, and records the result in a visual audit report.
- Optionally, it puts the new screen behind a feature flag (your own framework if it finds one), with the XML layout kept as a fallback.

Why now: Google announced at I/O 2026 that Android is "Compose first." The View toolkit is in maintenance mode, which Google's docs define as only highly critical fixes. RecyclerView, Fragment, ConstraintLayout and ViewPager2 get no significant updates beyond critical fixes, and the Layout and Navigation Editors get no new features. Google says it has no plans to deprecate or remove Views, so this is a pace decision, not a deadline.

My take: pixel parity is the easy half. The hard half is where state lives. A screen that looks identical can still hold state in the composable, read the ViewModel deep in the tree, or lose state on process death. Google's migration skill page focuses on visual parity, previews and a Compose UI test; it does not mention state hoisting. So review the plan for unidirectional data flow before you approve it, not after.

Where to start: two or three self-contained screens such as settings or about, as Google suggests. Ship one screen per PR through normal review and CI, then widen the scope.

Has anyone run the project-wide roadmap on a large app yet? How did it rank RecyclerView-heavy screens?

#AndroidDev #JetpackCompose #Kotlin #AndroidStudio #AIAgents

Sources:
1. Migrate your Views UI to Jetpack Compose with Android Studio (Android Developers Blog, Dec 9, 2026): https://developer.android.com/blog/posts/migrate-views-ui-to-jetpack-compose
2. Android UI development is Compose first (Android Developers Blog, May 19, 2026): https://android-developers.googleblog.com/2026/05/android-ui-development-is-compose-first.html
3. Compose first (Android Developers docs): https://developer.android.com/develop/ui/compose/first
4. Migrate XML Views to Jetpack Compose skill (Android Developers): https://developer.android.com/agents/skills/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/skill
