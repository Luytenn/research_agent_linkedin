# Research: Kotlin Ecosystem Security Digest #1 and the Kotlin toolchain CVEs

Date: 2026-12-12 (America/Lima). Category: Kotlin/Compose.

## Why this topic
Not covered in the last 30 days. Earlier Kotlin posts (Kotlin 2.5.0 features on 2026-12-08, Swift export Beta on 2026-12-11) did not cover security. JetBrains started a monthly security digest on Dec 4 and four CVEs against the Kotlin toolchain were published Dec 2, all fixed in 2.5.0. The Android blog's newest posts (Dec 3-10) were all covered already.

## Facts (with source)
- JetBrains published "Kotlin Ecosystem Security Digest #1" (blog.jetbrains.com, Dec 4, 2026), covering Kotlin, kotlinx, Ktor, Exposed. Primary page returned a client error to our fetcher; contents taken from certi.news summary (secondary) and cross-checked against CVE records.
- Kotlin Security Newsletter: "A monthly email digest to help you find the security fixes that matter to your Kotlin projects" (kotlinlang.org/security-newsletter).
- Kotlin docs, Security: "Starting with Kotlin 2.4.0, the Kotlin standard library for the JVM has an 18-month support window for each release line."
- Kotlin docs, Security: "Several Kotlin artifacts, including versions 2.4.21 and 2.5.0, depend on kotlin-reflect:1.6.10" (CVE-2024-7254); workaround "add an explicit dependency on kotlin-reflect version 2.3 or later."
- CVE-2026-135284: "In JetBrains Kotlin before 2.5.0 path traversal was possible via Kotlin Multiplatform dependency metadata". CVSS 3.1 8.1 High. Published 2026-12-02.
- CVE-2026-135282: "In JetBrains Kotlin before 2.5.0 code execution was possible via unsafe deserialization of KAPT classpath snapshots". Local, high complexity, high privileges. Published 2026-12-02.
- CVE-2026-135283: path traversal when unpacking the Kotlin/Native distribution, before 2.5.0, CVSS 5.3 (Red Hat draft 6.5).
- CVE-2026-135285: path traversal via package names of Kotlin/JS libraries, before 2.5.0, CVSS 4.2.
- CVE-2026-53914: "In JetBrains Kotlin before 2.4.20 code execution was possible via unsafe deserialization in the build cache metadata". CVSS 3.1 6.7 Medium, AV:L/AC:H/PR:H, CWE-502. Published 2026-06-26.
- CVE-2026-135271: "In JetBrains Kotlinx.serialization before 1.12.0 a DoS attack was possible via recursive JSON decoding". Published 2026-11-23.
- Ktor: CVE-2026-142047 (JWT issuer validation, before 3.6.2/3.5.3/3.4.4), CVE-2026-123317 (session forgery before 3.6.1). Server-side.
- Exposed before 1.5.1: SQL injection CVE-2026-108474 described as critical (certi.news only, not separately verified; not used in post).

## Opinions / interpretation (ours)
- Framing that the build toolchain reads inputs you didn't write (metadata, cache entries, distributions) is our synthesis.
- "A shared remote cache that any CI job can write to lowers that bar" is our opinion, labeled as such in the post.

## Contradictions
- CVE-2026-53914: a kotlinlang forum post says NIST scored it 9.8 while JetBrains rated it medium; the CVE.org record (CNA) gives 6.7. Post uses the CNA score.
- Forum reply says CVE-2026-53914 applies only with Gradle build cache enabled; not in the CVE record, not used as fact.
- Tproger reports 10 ecosystem fixes in 2026 vs 1 in each prior year and 54 OpenJDK fixes in October; secondary only, not used.
