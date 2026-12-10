# Research: Android Studio agent-driven Views to Compose migration (2026-12-10)

## Why this topic
Not covered in the last 30 days (memory/topics.md has Compose 1.13 on 2026-12-08, not migration tooling). Announced 2026-12-09 on the Android Developers Blog; directly relevant to Android/Compose engineers and to AI coding agents.

## Facts (primary sources)
### Android Developers Blog, 2026-12-09 (Burak Nehbit, PM Android Developer Experience) [1]
- "More than 72% of the top 1,000 apps use it [Compose] in production" (not used in post).
- "at Google I/O 2026 we announced that Android is Compose first ... the Views toolkit is in maintenance mode."
- "Views to Compose migration, now available in Android Studio Rabbit 3"; previewed at Android Dev Summit.
- Runs on the coding agent chosen in Android Studio: Antigravity, Claude, Codex, or another added agent (Settings > Tools > AI > Agents).
- Entry points: right-click layout XML > Migrate to Compose (also AI context menu, gutter icon); Code > Migrate Project to Compose: surveys layouts, prioritized roadmap, recommends where to start.
- Agent analyzes state, interactions, custom drawing, animations; writes a plan; "designed to wait for your approval before it changes your code."
- XML layouts become @Composable functions with previews; XML themes/styles mapped to Compose theme, can reuse existing Compose theme.
- Wires composables into the hosting Activity, Fragment, RecyclerView adapter or custom View; migrates view binding and interaction logic; designed to retain existing tests; adds Compose dependencies if missing.
- Before/after screenshots from existing UI/screenshot tests or an agent-written test; Android Studio records a visual audit report; if not matching, agent tells you what differs instead of reporting done.
- Rollout: optional feature flag (project's own framework when found), XML kept as fallback; or direct replacement with XML cleanup.
- Six-stage timeline in agent window; progress saved with conversation.
- Advice: start with two or three self-contained screens (settings, about); output goes through normal code review, CI, tests.
- Gemini in Android Studio users upgraded to Antigravity agent; after 2026-12-17 Gemini removed from Model Provider settings for the built-in agent (not used in post).

### Android Developers Blog, 2026-05-19 (Nick Butcher) [2]
- "all Android UI should be built with Compose; we call this going Compose First."
- View components in maintenance mode; "no plans to deprecate or remove View components"; critical bug fixes, no new features.
- Navigation Editor and Layout Editor in maintenance mode.

### Compose first docs page (last updated 2026-06-22) [3]
- View toolkit (android.widget) maintenance mode: "it will only receive highly critical fixes"; android.view still supported as plumbing.
- View-based libraries RecyclerView, Fragment, Navigation, ConstraintLayout, ViewPager2, MDC (Views): no significant updates beyond critical fixes.
- Existing tools no new features; new Studio UI tools Compose only. No deprecation timeline.

### Migrate XML Views to Jetpack Compose skill (last updated 2026-12-04) [4]
- Migrates UI only; goal pixel-perfect visual parity and functional integrity; 10 steps (candidate, analysis, plan with approval, baseline screenshot, deps, minimal theming, migrate with required Preview, replace usages via interop, validate + Compose UI test, remove XML).
- Page does not mention state hoisting or feature flags (linked reference files not checked).

## Opinions (author's, in post)
- Pixel parity is the easy half; state placement (hoisting, UDF, process death) is the review focus.
- One screen per PR.

## Not used
- 72% adoption figure (true per source but not needed), Gemini removal date, build-guidance post (same day, separate topic).
