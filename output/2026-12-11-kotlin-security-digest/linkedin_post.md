The first Kotlin Ecosystem Security Digest lists 20 CVEs. Several sit in client libraries that Android apps commonly ship, not only on servers.

JetBrains published issue #1 on December 4. It collects fixes for Kotlin, the kotlinx libraries, Ktor and Exposed, with affected and fixed versions, and issues are planned roughly monthly on the Kotlin blog and by email.

What matters for Android and KMP clients:
• kotlinx.serialization before 1.12.0: denial of service through recursive JSON decoding (CVE-2026-135271).
• Ktor client before 3.6.1: cookie injection in client cookie storage, because the Domain attribute was not validated (CVE-2026-123319).
• Ktor client before 3.6.2: responses to authorized requests could reach other users through the shared client cache (CVE-2026-142045), and the CIO engine could disclose proxy credentials to HTTPS origin servers (CVE-2026-142049).
The digest's upgrade target is Ktor 3.6.2 or later, which covers both rounds.

On the server, the heavier ones: session forgery through tampered encrypted session cookies in Ktor before 3.6.1 (CVE-2026-123317, CVSS 8.1), an LDAP authentication bypass fixed in Ktor 3.6.2, 3.5.3 and 3.4.4 (CVE-2026-142044, CVSS 7.4), and a critical SQL injection in Exposed before 1.5.1 (CVE-2026-108474).

Your build is in scope too. Kotlin 2.5.0 fixes four toolchain issues, including possible code execution involving KAPT classpath snapshots and path traversal in Kotlin Multiplatform dependency metadata.

Three practical steps:
1. Check resolved versions, not declared ones. Ktor and kotlinx.serialization often arrive transitively; ./gradlew :app:dependencies shows what actually ships.
2. Treat the Kotlin Gradle plugin as a dependency with CVEs. In my view this matters most on CI runners that build untrusted pull requests.
3. Stay on the latest patch. Since Kotlin 2.4.0 the JVM standard library gets 18 months of security support per release line, but fixes land on the newest release in that line (2.5.20, not 2.5.0).

Do you track Kotlin library CVEs in CI today, or only when a scanner flags them?

#Kotlin #AndroidDev #Ktor #KotlinMultiplatform #AppSecurity

Sources:
1. Kotlin Ecosystem Security Digest #1, JetBrains (Dec 4, 2026): https://blog.jetbrains.com/kotlin/2026/12/kotlin-ecosystem-security-digest-1-copy/
2. Kotlin Security Newsletter: https://kotlinlang.org/security-newsletter/
3. Kotlin standard library security support: https://kotlinlang.org/docs/releases.html#standard-library-security-support
4. CVE-2026-123317, Tenable: https://www.tenable.com/cve/CVE-2026-123317
5. CVE-2026-142045: https://securityonline.info/cve-watchtower/cve-2026-142045/
6. CVE-2026-142044: https://securityonline.info/cve-watchtower/cve-2026-142044/
7. CVE-2026-135271: https://stack.watch/vuln/CVE-2026-135271/
