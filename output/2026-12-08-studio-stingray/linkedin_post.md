Your Android module has two test buckets: test/ and androidTest/. AGP 9.6 is starting to break that rule.

Android Studio Stingray 1 is in the Canary channel (Canary 5 shipped December 3 with AGP 9.6.0-alpha08), and the most interesting item in its release notes is not an IDE feature. It is a Gradle DSL: test suites.

With testOptions.customSuites you declare named suites. Each one gets its own source set (src/<suiteName>/), its own dependencies, its own JUnit Platform engines and its own target variants. One suite can run JUnit 5 on the host, another Robolectric through the vintage engine, another instrumented tests on a device.

Why that matters in practice:

• Slow integration tests stop sharing a classpath and a task with fast unit tests.
• JUnit 5 on the host is configured in AGP's own DSL as a declared engine.
• A suite does not inherit testImplementation, so its dependencies stay explicit.
• Each suite gets its own task, for example testDebugUnitSuiteDefaultTestSuite, plus HTML, JUnit XML and optional JaCoCo reports, which is easy to split across CI jobs.

Now the fine print. The feature is experimental and opt-in (android.experimental.testSuiteSupport=true). It needs AGP 9.6.0-alpha03+, Gradle 9.7.1+ and JDK 17. Android Studio does not understand custom suites yet, so the editor may show unresolved references and you run them from Gradle. Suite tasks always rerun and skip the build cache. And check does not run them unless you wire them in with withTestTaskProviders.

My take: try it on a branch of one module, not your whole build. The DSL may change before stable, but the model (suites as first-class, per-engine, per-variant units) is clearly where Android testing is heading.

The same Canary also adds Model Assignment, which lets you pick a larger model for Agent Mode reasoning and a faster one for commit messages or next edit prediction, plus Compose Preview Screenshot Testing with HTML diff reports.

Would you move your Robolectric tests into their own suite, or keep everything in test/?

#AndroidDev #Gradle #AndroidStudio #Testing #Kotlin

Sources:
1. Release notes for Android Studio preview (Stingray 1), Android Developers: https://developer.android.com/studio/preview/features
2. Test suites in the Android Gradle plugin, Android Developers: https://developer.android.com/studio/preview/test-suites
3. Unit test suites, Android Developers: https://developer.android.com/studio/preview/unit-test-suites
4. Android Studio Stingray 1 Canary 5 now available, Android Studio Release Updates: https://androidstudio.googleblog.com/2026/12/android-studio-stingray-1-canary-5-now.html
