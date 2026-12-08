Kotlin 2.5.0 shipped on December 2, and the headline (Kotlin/Wasm is now Stable) is not the change most Android teams will feel first.

The ones that will show up in your build this week are quieter.

1. The unused return value checker is on by default. In `check` mode it warns when you ignore the result of a marked function, which includes most of the standard library. It is a warning, not an error, but on a codebase with warnings-as-errors it will surface fast. Use `val _ = call()` where dropping the result is intentional, mark your own APIs with `@MustUseReturnValues`, or switch to `full` mode to treat every function in the project as must-use.

2. The compiler is moving to JDK 17. Running it on an older JDK is now a compilation error you can bypass with `-Xallow-pre-17-runtime-jdk`, and that escape hatch goes away in 2.5.20. Check your CI images, not just your laptop.

3. Toolchain floor: minimum Android Gradle plugin is now 8.8.2, and full compatibility is listed for Gradle 8.14 through 9.8.1.

4. Name-based destructuring is the default in `only-syntax` mode. `val (x, y)` keeps its positional behaviour, and the new `(val x, val y)` form matches by property name. Nothing breaks, but it is worth agreeing as a team when to use which.

Beyond Android: Kotlin/Wasm is Stable and ready for production use, Swift export for Kotlin/Native is in Beta, and full value classes arrive as an experimental feature.

My takeaway: bump a branch, turn the new return-value warnings into a short cleanup task, and fix the JDK on CI before 2.5.20 forces it.

Which of these will hit your project first?

#Kotlin #AndroidDev #KotlinMultiplatform #WebAssembly #SoftwareEngineering

Sources:
1. What's new in Kotlin 2.5.0, Kotlin docs: https://kotlinlang.org/docs/whatsnew25.html
2. Kotlin releases, Kotlin docs: https://kotlinlang.org/docs/releases.html
3. Unused return value checker, Kotlin docs: https://kotlinlang.org/docs/unused-return-value-checker.html
4. "JetBrains выпустила Kotlin 2.5.0 со стабильным Kotlin/Wasm и Java 28", Tproger: https://tproger.ru/news/jetbrains-vypustila-kotlin-2-5-0-so-stabilnym-kotlin-wasm-i-jav
