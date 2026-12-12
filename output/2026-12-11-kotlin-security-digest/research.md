# Research: Kotlin Ecosystem Security Digest #1 (2026-12-11, America/Lima)

## Why this topic
Not covered in the last 30 days (memory/topics.md has Kotlin 2.5.0 features and Swift export, not ecosystem security). JetBrains started a monthly security digest; issue #1 (Dec 4, 2026) lists fixes that touch client libraries Android/KMP apps ship (Ktor client, kotlinx.serialization) plus server and toolchain issues.

## Facts (sourced)
- Digest #1, JetBrains Kotlin Blog, Dec 4, 2026, author Alina Dolgikh. Read via the Kotlin blog feed (blog.jetbrains.com blocked from this environment). 20 CVE IDs in total.
  - Kotlin 2.5.0 (fixed): CVE-2026-135284 path traversal in KMP dependency metadata (high), CVE-2026-135282 possible code execution via KAPT classpath snapshots (stack.watch: unsafe deserialization), CVE-2026-135283 path traversal unpacking Kotlin/Native distribution, CVE-2026-135285 path traversal via Kotlin/JS library package names.
  - Ktor 3.6.2 (7): CVE-2026-142044 LDAP auth bypass and CVE-2026-142047 JWT issuer validation (fixed 3.6.2, 3.5.3, 3.4.4); CVE-2026-142043 servlet web resources info disclosure (3.6.2, 3.5.3); CVE-2026-142046/142048 auth bypass with nested blocks or multiple required providers; CVE-2026-142045 client cache info disclosure; CVE-2026-142049 CIO proxy credential disclosure.
  - Ktor 3.6.1 (4): CVE-2026-123317 session forgery (high), CVE-2026-123318 request smuggling and CVE-2026-133255 DoS in CIO, CVE-2026-123319 client cookie injection.
  - kotlinx.serialization < 1.12.0: CVE-2026-135271 DoS via recursive JSON decoding.
  - kotlinx-io < 0.9.3: CVE-2026-135272 info disclosure from partial file writes on Node.js.
  - Earlier: Exposed < 1.5.1 CVE-2026-108474 critical SQL injection; Kotlin build tooling < 2.4.20 CVE-2026-53914 build cache code execution; Ktor WebSockets < 3.4.1 CVE-2026-68762 DoS.
  - Recommends latest applicable release; digest points to Ktor 3.6.2+.
- CVSS (third-party records, JetBrains gives none): CVE-2026-123317 8.1 High (Tenable, published 2026-11-06); CVE-2026-142044 7.4 High (SecurityOnline, published 2026-12-02); CVE-2026-142045 5.9 Medium, CWE-524 (SecurityOnline).
- stack.watch: CVE-2026-135271 published 2026-11-23, availability-only impact; CVE-2026-123319 missing Domain validation, published 2026-11-06; CVE-2026-142049 proxy credentials to HTTPS origin servers, published 2026-12-02.
- kotlinlang.org security newsletter: monthly email digest covering Kotlin, kotlinx, Ktor, Exposed; JVM news when relevant.
- kotlinlang.org releases: since Kotlin 2.4.0, JVM stdlib has 18-month support per release line; fix goes to the latest release in a line (2.5.20, not 2.5.0). 2.5 supported to June 2, 2028; 2.4 to Dec 3, 2027.

## Opinions / analysis (labelled in post)
- Build-tool CVEs matter most on CI runners that build untrusted PRs (author's view).
- "Several sit in client libraries Android apps commonly ship" is analysis: Ktor client and kotlinx.serialization run on clients.

## Contradictions / not used
- Tproger (Nov 27) reports "10 security fixes in 2026 vs one in each of the previous two years" and OpenJDK Oct 2026 update with 54 fixes. Count definition unclear vs 20 CVEs in the digest; not used in the post.
- Digest URL slug ends in "-copy"; it is the URL the feed gives, could not be confirmed on blog.jetbrains.com (blocked).
