One stage of a campaign Microsoft documented on December 8 is not malware at all: it is a legitimate open-source coding agent, installed on the victim's PC and handed a prompt.

The lure is classic ClickFix: a compromised site promising crypto prices shows a fake CAPTCHA that asks the visitor to press Win+R, paste and hit Enter. That PowerShell command installs two things. One is a fake "PDF Viewer" browser extension (no PDF code inside) that can read cookies, collect up to 5,000 history entries, capture the visible tab and form fields, and run remotely supplied JavaScript in Chrome, Edge, Brave and Opera.

The other is the new part: a task runner that downloads OpenCode if it is missing, writes a config with permissions set to "allow", and launches it with automatic approval, free-tier models and a per-device prompt fetched from the attacker's server. The fallback prompt, titled "Emergency backup stage 1/3", tells the agent to collect system details and the Chrome and Edge cookie databases, zip them and upload them. An hourly scheduled task, PDFViewerMaintenance, reinstalls everything, so removing the extension alone does not clean the machine.

Microsoft is clear that OpenCode is not vulnerable; it is abused. Their read on why: prompts let the operator retask each device without shipping new code, and the "backup" framing likely lowers refusal rates.

What I would take from this as an engineer:
- An agent binary on a machine is not evidence of compromise. An agent launched unattended, with blanket "allow" permissions, auto-approve and a prompt file you did not write, is a signal worth alerting on.
- Agent permission defaults matter. OpenCode's documented base policy allows most actions unless you add rules, so managed fleets should ship deny or ask rules for network, cookies and paths outside the project.
- Treat agents like any execution engine: inventory them, control installs, log how they launch.

Coding agents are becoming a general-purpose automation layer, for defenders and attackers alike. Does your team track which agents run on its machines, and with which permissions?

#AIAgents #CyberSecurity #ClickFix #AppSec #SoftwareEngineering

Sources:
1. Microsoft Security Blog, "ClickFix campaign targets crypto users with AI coding agent" (2026-12-08): https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/
2. Cyber Security News, "Hackers Hijack OpenCode AI Agent to Steal Browser Data in ClickFix Attacks on Crypto Users" (2026-12-09): https://cybersecuritynews.com/hackers-hijack-opencode-ai-agent
3. OpenCode docs, "Permissions": https://opencode.ai/docs/permissions/
4. Microsoft Security Blog, "Think before you Click(Fix): Analyzing the ClickFix social engineering technique" (2025-08-21): https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique
