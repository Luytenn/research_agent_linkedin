Your Google AI Ultra subscription now works inside OpenCode, Amp and Pi. Before you point it at work code, read which terms those requests run under.

On December 9, Google opened a 30-day pilot, through January 9, 2027: individual Ultra subscribers can sign in from seven third-party coding agents (Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode and Pi) and use Gemini 4 Neon, Carbon and Hydrogen plus Gemini 3.5 Flash-Lite from a separate monthly allowance, at no extra charge from Google.

The sign-in is well scoped. Pick "Google AI Ultra plan" in the agent's provider settings and connect your personal Google Account; the grant is inference-only: no Gmail, Drive, Chat, Gemini app chats, Cloud Billing or API keys.

The data terms are the part to read. According to Google's pilot user guide, as quoted by DEV Community and BetterToken, these requests follow the Gemini API terms for Unpaid Services, where prompts, code context, tool calls and responses may be logged and used to improve Google's models. The guide says not to send confidential or regulated enterprise code this way and points work code to a paid Gemini API key. Workspace and business accounts are not eligible during the pilot.

Other limits worth knowing:
- One monthly pool shared by all seven apps and four models, size unpublished, usage meter "coming soon".
- Reconnect every 7 days; on a remote machine or container the connection is bound to where setup started.
- Only listed apps with their built-in option. Unlisted apps, unofficial plugins or proxies may permanently cost you access to the feature, and reusing an Antigravity login elsewhere breaks Antigravity's terms.

My takeaways for engineers:
1. A narrow OAuth scope limits what the agent can reach. It says nothing about what happens to the code you send. Check both.
2. Keep two clearly separated setups: personal plan for side projects, paid API key or company-approved provider for employer code.
3. Treat it as a trial, not capacity planning: quota unknown, pilot ends January 9.

How does your team decide which model accounts a coding agent may use on company repos?

#AIAgents #CodingAgents #Gemini #DeveloperTools #SoftwareEngineering

Sources:
1. Try your Google AI Ultra plan in eligible coding agents. Google (The Keyword), 2026-12-09. https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/
2. Google letting AI Ultra subscribers use Gemini 4 in other coding agents. 9to5Google, 2026-12-09. https://9to5google.com/2026/12/09/google-ai-ultra-gemini-agents/
3. Google AI Ultra now works in seven coding agents. DEV Community, 2026-12-10. https://dev.to/zealot2002/google-ai-ultra-now-works-in-seven-coding-agents-the-user-guide-draws-a-narrower-line-on-who-553l
4. Google AI Ultra in OpenCode, Pi & Hermes: Setup & Quota. BetterToken, 2026-12-10. https://bettertoken.ai/en/blog/google-ai-ultra-opencode-pi-hermes-setup/
