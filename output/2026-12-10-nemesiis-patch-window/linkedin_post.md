An AI-assisted researcher reported a critical Microsoft flaw on December 2. Microsoft patched it on December 8. Attackers were probing servers within a day.

NemesIIS (CVE-2026-142748, CVSS 9.8) is a chain of logic bugs in ASP.NET on .NET Framework: unauthenticated remote code execution on IIS with a single HTTP request. No memory corruption, no special app, no non-default setting.

Adam Kues of Searchlight Cyber found it in about a month of reviewing IIS with OpenAI's Daybreak models. OpenAI used Codex to analyze Exchange and SharePoint binaries, verified results in its own lab and designed temporary protections. Mitigations went to Cloudflare and Akamai before the patch.

Then the other clock started. GreyNoise, Shadowserver, VulnCheck and watchTowr reported exploitation attempts within a day of Patch Tuesday. CISA added it to KEV with a December 12 federal deadline. Huntress saw activity on 1,579+ servers in about 1,437 organizations, mostly probes so far.

What I take from it as an engineer:

1. Same code is not same risk. On the Exchange server OpenAI tested, the chain gave unauthenticated RCE; SharePoint needed an account that can edit site content. Assess exposure per product.

2. The patch window is now hours. Patch diffs and writeups speed up attackers too. Have a same-day path for internet-facing servers, and WAF rules for the ones you can't restart yet.

3. Patching may not be the end. Tenable's FAQ cites reports that the update does not invalidate existing ASP.NET machine keys. If a server was exposed, rotate its keys.

4. Inventory the boring stuff. Microsoft lists .NET Framework on Windows 10, 11 and Server 2016 to 2025 (Searchlight says 2012 too). The default IIS site and WSUS were flagged as exposed. ASP.NET Core and .NET 5+ are not affected.

AI is shrinking discovery time. The weak link is the last mile: getting the fix onto servers.

How fast can your team patch an internet-facing server after Patch Tuesday?

#CyberSecurity #AIAgents #DotNet #VulnerabilityManagement #DevSecOps

Sources:
1. OpenAI, Scaling a coordinated response to critical vulnerabilities (Dec 8): https://openai.com/index/vulnerability-response-with-ai
2. Searchlight Cyber, NemesIIS advisory (Dec 8): https://www.slcyber.io/research/nemesiis
3. Tenable, NemesIIS FAQ (Dec 9): https://www.tenable.com/blog/cve-2026-142748-nemesiis-faq-remote-code-execution-in-microsoft-iis-asp-net-framework
4. Dark Reading (Dec 9): https://www.darkreading.com/vulnerabilities-threats/critical-microsoft-nemesiis-flaw-active-exploitation
5. SecurityWeek (Dec 9): https://www.securityweek.com/microsoft-nemesiis-vulnerability-exploited-within-hours-of-disclosure/
