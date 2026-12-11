Claude Duet now asks for approval about a third less often before email, calendar and document work. That is the headline change as Anthropic's proactive work agent leaves research preview, and it is worth reading what still stops it.

On December 10, Anthropic dropped the Duet waitlist for Pro, Max, Ultra and Team plans in more than 150 countries, on iOS, Android, Mac and the web. Enterprise can request a private beta. The EEA, the UK and Switzerland are not included yet. Duet runs on Claude Opus 5.5 by default, works from its own cloud computer and browser, and keeps going after you close the app.

What changed in the approval model:

- Fewer check-ins, and each one now comes with a recommendation.
- Standing rules, such as "post in this Slack channel without asking".
- Some steps can never be set to "don't ask me again": paying or sending money, deleting an order, creating an account. Trading securities and moving money between accounts stay off-limits even with approval.
- A classifier built on Claude Code's auto mode checks each important action against what you asked for, outside the model, so text hidden in a web page shouldn't steer that check.
- Duet can start Claude Code sessions and message them without a permission card each time; auto mode checks each request instead.

The parts I would read twice. Duet inherits the apps, skills and memory of your Claude account, and switching an app off in one place switches it off in both. Disconnecting an app stops new access, but what Duet already learned stays until you reset its memory. Anthropic's own safety page says classifiers will sometimes miss things, that the sign-in form can be imitated, and, in the version I read, that a penetration test of the cloud browser was still running.

My takeaways if you try it at work:

1. Treat every standing rule as a permission grant and write down why it exists.
2. Read the full recipient list on each approval. Fewer prompts make each one matter more.
3. Reset memory when you disconnect a sensitive app.
4. Enter passwords only inside a sign-in you started in the Claude app.

Which action would you let an agent take without asking?

#AIAgents #Claude #Anthropic #AISafety #Productivity

Sources:
1. Claude Duet: the waitlist is lifted. Anthropic (claude.com), 2026-12-10. https://claude.com/resources/articles/claude-duet-waitlist-lifted
2. Claude Duet: safety, privacy and security. Anthropic (claude.com). https://claude.com/resources/articles/claude-duet-safety-privacy-and-security
3. Anthropic's Claude Duet AI agent for work leaves research preview and drops its waitlist. SiliconANGLE, 2026-12-10. https://siliconangle.com/2026/12/10/anthropics-claude-duet-ai-agent-for-work-leaves-research-preview-and-drops-its-waitlist/
4. Anthropic opens Claude Duet to more than 150 countries. The Rundown AI. https://www.therundown.ai/news/claude-duet-global-rollout
