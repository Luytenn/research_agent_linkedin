An agent that asks you less often is only as safe as the rules you gave it.

On December 10, Anthropic took Claude Duet out of research preview and dropped the waitlist. Duet is a proactive work agent: a separate app (iOS, Android, Mac and claude.ai/duet) that checks your connected email, calendar and other tools, sends a morning brief, and messages you when something needs attention. It runs on Claude Opus 5.5 by default, on its own cloud computer and browser.

Availability: Pro, Max, Ultra and Team plans in more than 150 countries. Not yet in the EEA, UK or Switzerland. Enterprise customers can request a private beta.

The engineering story is in what changed since the preview:
• Anthropic says Duet now asks about a third less often before email, calendar and document work, and adds a recommendation when it does ask
• You can set standing rules, such as letting it post in one Slack channel without asking
• It can start Claude projects and Claude Code sessions and message them without a permission card each time; auto mode checks each one
• Payments and deletions still require your approval, and a classifier checks important actions against your request

Fewer prompts is the right goal: preview testers told SiliconANGLE it asked too often on routine tasks, and approval fatigue trains people to click yes. But it moves the control point. Once the agent stops asking, the standing rules and the classifier are your policy, and an agent that can message your coding sessions sits upstream of your repos.

Practical takeaways if you turn it on:
• Write standing rules like firewall rules: narrow scope (one channel, one folder), least privilege first
• Connect only the tools you want it to act on, and review what each connector can write
• Watch the bill: Duet shares usage limits with Claude and Claude Code, and early users on Reddit (via TechRadar) say simple tasks like email cleanup used significant credit

Caveat: the "a third less often" figure is Anthropic's own, not independently measured.

Which action would you let an always-on agent take without asking you first?

#AIAgents #Claude #Anthropic #Automation #AISafety

Sources:
1. Anthropic (Claude), "Work has a new rhythm with Claude Duet" (Dec 10, 2026): https://claude.com/resources/articles/claude-duet-waitlist-lifted
2. Anthropic (Claude), "Introducing Claude Duet" (Oct 21, 2026, updated Dec 10): https://claude.com/resources/articles/claude-duet
3. SiliconANGLE, "Anthropic's Claude Duet AI agent for work leaves research preview and drops its waitlist" (Dec 10, 2026): https://siliconangle.com/2026/12/10/anthropics-claude-duet-ai-agent-for-work-leaves-research-preview-and-drops-its-waitlist/
4. TechRadar, "Anthropic finally ends the wait-list for its proactive Claude Duet AI agent" (Dec 11, 2026): https://www.techradar.com/ai-platforms-assistants/anthropic-finally-ends-the-wait-list-for-its-proactive-claude-duet-ai-agent-but-some-users-arent-happy-it-comes-as-a-separate-app
