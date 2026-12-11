# Sources

1. Opinionated Build Guidance for Large Projects. Android Developers Blog (Aurimas Liutikas), published 2026-12-09. https://developer.android.com/blog/posts/opinionated-build-guidance-for-large-projects
   Key: announces opinionated guide, build-snippets repo, updated troubleshooting pages.
2. Best practices for very large projects. Android Developers, last updated 2026-12-09. https://developer.android.com/build/large-projects
   Key: gradle.properties, convention plugins, JVM modules (15 vs 93 tasks), no flavors, no debug in libraries, minimal app module, Gradle Profiler, JFR.
3. Optimize your build speed. Android Developers, last updated 2026-12-08. https://developer.android.com/build/optimize-your-build
   Key: configuration cache via Build Analyzer, KSP over kapt, static versions, GC > 5% heap rule.
4. Isolated Projects. Gradle User Manual (9.9.3), no date shown. https://docs.gradle.org/current/userguide/isolated_projects.html
   Key: incubating since 9.7.0, property name, allprojects/subprojects violations, enables configuration cache.
5. android/build-snippets. GitHub (Google), no date shown. https://github.com/android/build-snippets
   Key: Apache-2.0 sample project behind the docs snippets.
