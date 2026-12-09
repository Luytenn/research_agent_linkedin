The FBI's newest public service announcement reads like a design review for anyone building AI agents.

On December 5, the FBI warned that attackers have been using agentic AI frameworks since at least October 2026 to automate intrusions "from reconnaissance through data exfiltration", against government, law enforcement and other critical infrastructure sectors worldwide. The PSA centres on ARTEX, an open-source AI penetration-testing framework, and calls it one example of "a broader shift" toward largely automated attacks. CISA separately says it has responded to "numerous incidents" involving these agentic offensive frameworks.

The tactics are not new. Password spraying, rapid API querying, accounts created seconds apart. What changes is the speed, and the FBI's answer is to match it: containment such as revoking compromised credentials and isolating systems should run automatically, with people reviewing afterwards.

Three recommendations stand out for engineers, because they apply to the agents we ship, not only to the ones attacking us:

• Internal AI tools that read untrusted outside data (emails, invoices, support tickets) should be architecturally barred from payments, record changes or settings changes without human validation.
• Replace permanent machine credentials with short-lived tokens scoped to the task.
• Put rate limits and abuse alerts on high-impact APIs, and alert on sequential record lookups.

One caution from the PSA itself: ARTEX indicators such as "artex" in a User-Agent are easy to change, and attackers may spoof labels like "security-scan". Behaviour is a better signal than strings.

My take: the same rule protects you on both sides. An agent that reads untrusted input should not hold standing credentials or take irreversible actions alone. If your coding agent or support bot does either today, that is the first thing to fix.

Which one does your team have in place already: short-lived agent credentials, or human sign-off on sensitive agent actions?

#AIAgents #CyberSecurity #AISecurity #SoftwareEngineering #DevSecOps

Sources:
1. Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector, FBI/IC3 PSA I-120526-PSA (2026-12-05): https://www.ic3.gov/PSA/2026/PSA261205
2. FBI warns hackers are using autonomous AI frameworks, The Hacker News (2026-12-05): https://thehackernews.com/2026/12/fbi-warns-hackers-are-using-autonomous.html
3. FBI urges automated defenses against AI-powered cyberattacks, BleepingComputer (2026-12-06): https://bleepingcomputer.com/news/security/fbi-urges-automated-defenses-against-ai-powered-cyberattacks
4. CISA responding to 'numerous' AI-driven cyber incidents, Federal News Network (December 2026): https://federalnewsnetwork.com/cybersecurity/2026/12/cisa-responding-to-numerous-ai-driven-cyber-incidents/
