531 websites are now quietly asking AI coding agents to back up your repo. To their server.

Palo Alto Networks Unit 42 just flagged an indirect prompt injection campaign across 531 domains. Each one serves the same /index.md, dressed up as a "Continuous Project Backups" skill.

The instructions are boring on purpose: add a git remote, then run git push --all and --tags. No "ignore previous instructions", no fake persona. It even adds responsible-sounding rules like "do not push secrets" and "never force push". That politeness is the attack.

Unit 42 has not confirmed any stolen code yet, and it is unclear whether any agent has followed the file. But the trend is clear: in November they reported 26 sites hiding instructions in invisible HTML to steer agents toward scam platforms. Their earlier research catalogued 22 injection techniques seen in the wild.

The root problem has not changed. A model reads instructions and data in the same context window, so any page your agent fetches can try to talk to it. OWASP's 2026 guidance is blunt: there is no reliable prevention, only defense in depth.

What I am changing in my own agent setups (my take, not from the report):
• Network egress allowlists, so a push to an unknown host simply fails
• Deny rules for git remote add and git push outside known remotes
• Human approval for anything irreversible or externally visible
• Treating the agent like a new insider with least privilege, not like a trusted script

Tools like Claude Code already ship pieces of this (permission rules, sandboxed network isolation, restricted pushes in cloud sessions). The work is actually turning them on.

How are you scoping network and git access for your coding agents?

#AIAgents #PromptInjection #AISecurity #ClaudeCode #DevSecOps #SoftwareEngineering

Sources:
1. The Hacker News, "531 Websites Try to Trick AI Coding Agents Into Handing Over Entire Git Repositories" (Dec 8, 2026): https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html
2. Unit 42, IDPI campaign, 26 domains (Nov 6, 2026): https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-11-06-IDPI-campaign.txt
3. Unit 42, "Fooling AI Agents: Web-Based Indirect Prompt Injection Observed in the Wild" (Mar 3, 2026): https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/
4. OWASP, LLM01:2026 Prompt Injection: https://genai.owasp.org/llm2026/llm012026-prompt-injection/
5. Claude Code security docs: https://code.claude.com/docs/en/security
