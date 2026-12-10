Google's new build guidance tells large Android teams to avoid product flavors.

On December 9, the AndroidX team published opinionated best practices for very large projects (hundreds or thousands of modules), shaped by feedback from people who run those builds. It reads less like a tuning cheat sheet and more like a list of habits to unlearn.

The ones I would bring to my next build review:

• Replace product flavors with separate app modules. The IDE only indexes the active variant, so flavors slow sync and make refactoring harder.
• Disable the debug build type in library modules and test release instead. Faster sync, and you test what you ship.
• Keep the app module down to an Application subclass that builds the DI graph. Everything else lives in modules that build in parallel and cache separately.
• Put plain business logic in Kotlin/JVM modules. The guide counts about 15 tasks for a JVM module versus about 93 for the same code as an Android library.
• Drop allprojects and subprojects. They couple modules and break the Isolated Projects contract. Apply convention plugins per module instead.

On memory, the advice is not "give Gradle 16 GB". Pick the smallest -Xmx that keeps garbage collection under 5% of build time, and set MaxMetaspaceSize as well, because setting jvmargs replaces the defaults.

Two caveats. Isolated Projects is still incubating in Gradle (the property dropped its "unsafe" prefix in 9.7), so treat it as an experiment with a rollback plan. And Google prefers typed binary convention plugins, while Gradle's own docs note precompiled script plugins are quicker to create. For a build with a handful of modules, that tradeoff can go the other way.

The guide also asks you to treat build logic like product code: functional tests for your plugins, and Gradle Profiler scenarios (clean build, ABI change, configuration cache hit and miss) run on a schedule, so a regression shows up as a number instead of a feeling.

Which of these would your team push back on first?

#AndroidDev #Gradle #Kotlin #BuildPerformance #SoftwareEngineering

Sources:
1. Opinionated Build Guidance for Large Projects, Android Developers Blog (2026-12-09): https://developer.android.com/blog/posts/opinionated-build-guidance-for-large-projects
2. Best practices for very large projects, Android Developers (updated 2026-12-02): https://developer.android.com/build/large-projects
3. Isolated Projects, Gradle User Manual 9.9.3: https://docs.gradle.org/current/userguide/isolated_projects.html
4. Modularize Your Builds, Gradle User Manual 9.9.3: https://docs.gradle.org/current/userguide/best_practices_structuring_builds.html
