Google's new Android build guidance tells large teams to stop using product flavors. That one line says a lot about where build time actually goes.

On December 9, the AndroidX team published "Best practices for very large projects", an opinionated guide built from community experience, with a companion sample repo (android/build-snippets, Apache-2.0). It is less a list of flags than a set of structural rules:

• Keep business logic in Kotlin/JVM modules unless it needs Android resources or packaging. The guide's example: about 15 tasks for :lib:build as a JVM module versus about 93 as an Android library.
• Replace product flavors with separate app modules (app-common plus one module per variant, each with its own applicationId). Flavors slow IDE sync because the IDE indexes only the active variant.
• Disable the debug build type in library modules, test against release, and give the app's debug type a release fallback.
• Keep the app module minimal: the Application class and DI setup (@HiltAndroidApp), so the rest builds in parallel and caches in smaller pieces.
• Share build logic through typed binary convention plugins in an included build-logic, not allprojects or subprojects blocks, which break Gradle's Isolated Projects. Avoid type-safe project accessors.

The gradle.properties advice is familiar: build cache, parallel execution, parallel configuration cache, read-only configuration cache on ephemeral CI, and Isolated Projects if you can (still incubating; the property is org.gradle.isolated-projects from Gradle 9.7). On heap, the rule is not "use 8 GB" but "use the smallest -Xmx that keeps garbage collection under 5% of build time", and set metaspace too, because org.gradle.jvmargs replaces the defaults.

The last two sections are the ones teams skip: benchmark regularly with Gradle Profiler scenarios (clean build, ABI change, configuration cache hit and miss, IDE sync), and when one task is slow, profile that task with Java Flight Recorder via jcmd instead of profiling a whole ./gradlew build.

My takeaway: most of these rules make your module graph more honest, and the flags only pay off once the graph is. If you adopt one thing this quarter, put a Gradle Profiler scenario in CI so you can see whether a change helped.

Which of these would be hardest to adopt in your codebase: dropping flavors, or turning off debug in libraries?

#AndroidDev #Gradle #Kotlin #BuildPerformance #MobileEngineering

Sources:
1. Android Developers Blog, "Opinionated Build Guidance for Large Projects" (Dec 9, 2026): https://developer.android.com/blog/posts/opinionated-build-guidance-for-large-projects
2. Android Developers, "Best practices for very large projects" (updated Dec 9, 2026): https://developer.android.com/build/large-projects
3. android/build-snippets on GitHub: https://github.com/android/build-snippets
4. Gradle User Manual, "Isolated Projects": https://docs.gradle.org/current/userguide/isolated_projects.html
