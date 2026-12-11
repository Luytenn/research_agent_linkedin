# Research: Google AI Ultra plan in third-party coding agents (pilot)

Date (America/Lima): 2026-12-11. Category: AI Agents.

## Why this topic
New on Dec 9-10 and not covered in memory/topics.md. Previous posts covered agent identity and OAuth grants for Claude Managed Agents and Gemini team minis, but not consumer-subscription sign-in into third-party coding agents and the data terms that come with it.

## Facts (primary: blog.google, 2026-12-09)
- 30-day pilot from Dec 9, 2026 through Jan 9, 2027; may be extended or expanded.
- Apps: Amp, fx from Vercel, Hermes Agent, omp, OpenClaw, OpenCode, Pi.
- Models: Gemini 4 Neon, Carbon, Hydrogen; Gemini 3.5 Flash-Lite.
- Separate monthly allowance (size not stated); does not affect Antigravity, Gemini app or AI Studio limits; after it runs out, connect a Gemini API key. No additional charge from Google; apps may charge for their own features.
- Flow: provider settings -> "Google AI Ultra plan" -> system browser -> personal account -> Connect.
- Inference-only; no access to Gmail, Drive, Chat, Gemini app chats, Cloud Billing or API keys. Disconnect in the app or at Google Account connections.
- Eligible: individual Ultra subscribers and family plan managers with personal @gmail.com. Not eligible: family members, Pro/Plus, Workspace, Education, Ultra for Business. Work or commercial code: paid Gemini API key recommended.
- Only officially listed apps with their built-in option; reusing an Antigravity login or unofficial plugin remains against Antigravity ToS. Antigravity stays the "primary home" for heavy coding.

## Facts from Google's user guide, via secondary sources (guide itself not retrievable)
- Requests follow Gemini API Additional Terms for Unpaid Services; prompts, code context, tool calls and responses may be logged and used to improve Google products and models (DEV Community, BetterToken).
- "Do not send confidential or regulated enterprise code using a personal Google AI Ultra plan."
- One monthly pool shared across all apps and models; size unpublished; usage meter "coming soon".
- Reconnect every 7 days; remote machine/container connection bound to where setup started.
- Unlisted apps, unofficial plugins or proxies "may result in permanent loss of access to this feature".

## Opinions (not used as fact)
- DEV Community author: try it for side projects, keep work code off it.
- Hacker News commenters: quota generous vs others / unclear; objections to banning Pi forks; reports of Antigravity suspensions.
