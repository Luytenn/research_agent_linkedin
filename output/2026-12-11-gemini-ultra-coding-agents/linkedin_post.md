A personal AI subscription in your coding agent is a personal license, not a procurement path for your team's repos.

On December 9, Google started a 30-day pilot that lets Google AI Ultra subscribers use their plan in seven third-party coding agents: Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode and Pi. It runs through January 9, 2027.

How it works: in the agent's model provider settings you pick "Google AI Ultra plan", sign in through the system browser and choose a Gemini 4 model (Neon, Carbon, Hydrogen) or Gemini 3.5 Flash-Lite. Usage comes from a separate monthly allowance, so it does not eat into your Antigravity, Gemini app or AI Studio limits. When the allowance runs out, you can connect a Gemini API key.

The scoping is well designed. The grant is inference-only: the app can run model requests, but gets no access to Gmail, Drive, Chat, Gemini app chats, Cloud Billing or your API keys. You can revoke it in the app or on your Google Account connections page.

Read the fine print before you point it at work code:
- Only individual Ultra subscribers and family plan managers on a personal Gmail account qualify. Workspace, Education and Ultra for Business accounts are excluded.
- Google's own post says work or commercial code should go through a paid Gemini API key.
- TestingCatalog, citing Google's AI Studio docs, reports that requests fall under the Gemini API terms for unpaid services, so prompts, code context and responses may be used to improve Google's models.
- Google does not publish the allowance size, and apps, models and limits may change.
- Reusing an Antigravity login or an unofficial plugin in another app still violates Antigravity's terms. Use only the listed apps and their built-in option.

My take: this is a good way to try Gemini 4 inside the harness you already use. For anything under an employer's NDA, the safer setup is the boring one: an org-billed API key under paid terms, with a data policy your security team has read.

Which account is your coding agent billing today: yours, or your company's?

#AIAgents #Gemini #CodingAgents #DeveloperTools #SoftwareEngineering

Sources:
1. Try your Google AI Ultra plan in eligible coding agents, Google Keyword blog (Dec 9, 2026): https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/
2. Google letting AI Ultra subscribers use Gemini 4 in other coding agents, 9to5Google (Dec 9, 2026): https://9to5google.com/2026/12/09/google-ai-ultra-gemini-agents/
3. Google brings AI Ultra plans to third-party coding agents, TestingCatalog (Dec 10, 2026): https://www.testingcatalog.com/google-brings-ai-ultra-plans-to-third-party-coding-agents/
