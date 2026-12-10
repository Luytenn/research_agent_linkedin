# Research: NemesIIS (CVE-2026-142748), AI-assisted discovery vs. the patch window (2026-12-10)

## Why this topic
OpenAI's coordinated-response post (Dec 8) and in-the-wild exploitation reports (Dec 9) are not in memory/topics.md. Earlier crypto post (2026-12-09 ai-crypto-p256) covered AI-found crypto weaknesses, not this flaw. Fits AI agents (Codex/Daybreak in vulnerability research) and engineering automation (patch pipelines). Found via dev.to AI Daily Digest 2026-12-10 (discovery only).

## Facts (from sources)
- OpenAI, 2026-12-08: Adam Kues (Searchlight Cyber) found a chain of logic flaws in .NET on Windows using Codex and Daybreak models; code shared by Exchange Server and SharePoint Server. OpenAI analyzed both products' binaries with Codex, verified in controlled labs on systems it owns. Exchange (tested server): unauthenticated RCE. SharePoint: needed an account with permission to add or edit site content. Jointly reported to Microsoft, notified CISA; Codex used to design and test temporary protections. Daybreak access expanded to trusted researchers, vendors, OSS maintainers, essential-service defenders. Quote: "a narrowing window to get ahead".
- Searchlight Cyber advisory, 2026-12-08 (Kues): pre-auth RCE in IIS + ASP.NET Framework; logic-based, no memory corruption; single HTTP request; default config; ~one month of review assisted by Daybreak; reported to Microsoft Dec 2 with OpenAI; mitigations shared with Cloudflare and Akamai; technical writeup initially withheld. Says Server 2012 through 2025. Page has template placeholder text (draft-like).
- Tenable FAQ, 2026-12-09 (modified 12-10): CVSS 9.8; Microsoft lists .NET Framework on Windows 10, 11, Server 2016-2025; .NET Core/.NET 5+ not affected; patched Dec 8 Patch Tuesday; CISA KEV Dec 9, due Dec 12; Huntress 1,579+ servers in ~1,437 orgs as of Dec 9 21:00 UTC, mostly probed; Beaumont ~3.7M internet-facing IIS (Shodan estimate, not used); Blackpoint: updates do not invalidate existing ASP.NET machine keys; Field Effect: stolen key can regain code execution after patch.
- Dark Reading, 2026-12-09 (Rob Wright): attempts <24h after disclosure; GreyNoise from Wed 07:00 UTC; Shadowserver large-scale attempts with payloads; VulnCheck honeypots; CISA KEV; default IIS site and WSUS do not set modern TargetFramework and remain exposed to VulnCheck's method; VulnCheck 2M+ IIS hosts (not used).
- SecurityWeek, 2026-12-09 (Ionut Arghire): watchTowr saw exploitation hours after Patch Tuesday; Microsoft recommends restart after patch and published interim Azure WAF rules.

## Opinions (labelled in post)
- "Patch window is now hours", "weak link is the last mile": author's view.
- OpenAI's "narrowing window" framing: vendor opinion.

## Not used
- Exact counts of exposed servers (3.7M vs 2M, estimates conflict).
- Legacy path handling workaround (Bitdefender reports no effect in some cases).
- BleepingComputer article (fetch error).
- Exploit details (intentionally omitted).
