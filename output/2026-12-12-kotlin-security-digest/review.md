# Review

## Fact-check (fact-checker procedure, each claim against the CVE record or Kotlin docs)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Digest #1 published Dec 4, covers Kotlin, kotlinx, Ktor, Exposed | certi.news; Tproger; newsletter page | supported (secondary) | Primary blog page not retrievable |
| Kotlin 2.5.0 fixes four issues affecting all earlier versions | CVE records 135282-135285 ("before 2.5.0") | supported | |
| KMP dependency metadata path traversal, CVSS 8.1 High | OpenCVE CVE-2026-135284 | supported | |
| KAPT classpath snapshot unsafe deserialization -> code execution | stack.watch CVE-2026-135282 | supported | |
| Native distribution unpacking + JS package names path traversal | OpenCVE 135283, 135285 | supported | |
| CVE-2026-53914 build cache metadata, before 2.4.20 | CVE.org | supported | Wording fixed: "via unsafe deserialization in build cache metadata" |
| 53914 scored 6.7 Medium by CNA, needs local access and high privileges | CVE.org vector AV:L/PR:H | supported | Fixed: removed "attacker who can write cache entries" (forum-only claim) |
| kotlinx.serialization <1.12.0 DoS via recursive JSON decoding | stack.watch CVE-2026-135271 | supported | |
| Artifacts incl. 2.4.21 and 2.5.0 depend on kotlin-reflect 1.6.10; CVE-2024-7254; workaround 2.3+ | Kotlin docs (verbatim) | supported | |
| Ktor 3.6.2 has the latest fixes | certi.news, CVE-2026-142047 | supported | Fixed: advice scoped to Ktor backends (fixes are server-side) |
| 18-month stdlib security support since 2.4.0 | Kotlin docs (verbatim) | supported | |
| Remote shared cache lowers the bar | n/a | opinion | Labeled "My read" |
No unsupported claims remain. Contradiction noted: forum says NIST 9.8 for CVE-2026-53914; post uses the CNA 6.7.

## Checklist
- Accuracy: pass. Every number from a CVE record or Kotlin docs; digest contents cross-checked against CVE records.
- Originality: pass. Own angle (toolchain as attack surface for Android teams); no copied paragraphs.
- Writing: pass. Hook first line, short paragraphs, 3 takeaways, question, 5 hashtags, 2,865 characters.
- Relevance: pass. Kotlin/Android build security.
- Image: pass. 1920x1080 rendered locally, headline, subtitle, 4 chips and footer fit.
- Sources: pass with caveat. Primary JetBrains digest page could not be fetched; claims rely on CVE records and Kotlin docs (primary) plus a secondary summary.
