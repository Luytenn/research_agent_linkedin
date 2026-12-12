Your Kotlin compiler now has its own CVE list, and four of its entries are fixed only in Kotlin 2.5.0.

On Dec 4, JetBrains published its first Kotlin Ecosystem Security Digest, a monthly round-up of security fixes across Kotlin, kotlinx, Ktor and Exposed. For Android teams, the useful part is not the server bugs. It is how much of the list lives in the build.

Kotlin 2.5.0 fixes four issues that affect every earlier version: path traversal via Kotlin Multiplatform dependency metadata (CVSS 8.1, High), code execution via unsafe deserialization of KAPT classpath snapshots, and path traversal when unpacking the Kotlin/Native distribution and via Kotlin/JS library package names. An older one, CVE-2026-53914, allowed code execution via unsafe deserialization in build cache metadata before 2.4.20.

The common thread: your toolchain reads inputs you didn't write. Dependency metadata, cache entries and downloaded distributions all cross a trust boundary. The build-cache issue scores 6.7 (Medium) from the CNA because it needs local access and high privileges. My read: a shared remote cache that any CI job can write to lowers that bar more than most teams assume.

On the runtime side, kotlinx.serialization before 1.12.0 allowed denial of service via recursive JSON decoding. If your app parses JSON from a server, a deep link or a file you don't control, that is your crash.

One quiet one in Kotlin's own security docs: several artifacts, including 2.4.21 and 2.5.0, still depend on kotlin-reflect 1.6.10, which carries a Protobuf CVE (CVE-2024-7254). The documented workaround is an explicit kotlin-reflect 2.3+ dependency. Version catalogs won't catch that for you; dependency resolution reports will.

What I'd do this sprint:
- Move to Kotlin 2.5.0 and kotlinx.serialization 1.12.0, and if you also run a Ktor backend, get it to 3.6.2.
- Make the remote build cache read-only for anything that isn't a trusted CI job.
- Add your toolchain (Kotlin Gradle plugin, KAPT, Native distribution) to the same scanning you run on app dependencies.

Also worth knowing: since Kotlin 2.4.0, each JVM standard library release line gets 18 months of security support, so "which Kotlin are we on" is now a support question, not just a features question.

Does your team scan build tooling the same way it scans app dependencies?

#Kotlin #AndroidDev #AppSecurity #SupplyChainSecurity #Gradle

Sources:
1. Kotlin Ecosystem Security Digest #1 (JetBrains, Dec 4, 2026), as summarized by certi.news: https://certi.news/en/article/19194
2. Kotlin docs, Security: https://kotlinlang.org/docs/security.html
3. CVE-2026-135284 record (OpenCVE): https://app.opencve.io/cve/CVE-2026-135284
4. CVE-2026-53914 record (CVE.org): https://cveawg.mitre.org/api/cve/CVE-2026-53914
5. CVE-2026-135271, kotlinx.serialization (stack.watch): https://stack.watch/vuln/CVE-2026-135271/
