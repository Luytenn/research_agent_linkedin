# Research: Claude Duet leaves research preview (2026-12-11)

## Why this topic
Claude Duet (Anthropic's proactive work agent) left research preview on 2026-12-10. Not covered in memory/topics.md. Angle: the approval model changed (fewer check-ins, standing rules), so what still stops the agent matters for anyone using it at work.

## Facts (official, claude.com waitlist article, 2026-12-10)
- Out of research preview, no waitlist; Pro, Max, Ultra, Team; more than 150 countries; iOS, Android, Mac, web (claude.ai/duet).
- Not yet in the EEA, UK or Switzerland. Enterprise: private beta via account team / contact sales.
- Default model Claude Opus 5.5. Cloud computer and browser; 15,000+ connectors and plugins; Tasks tab.
- Asks about a third less often than in the research preview before email, calendar and document work; each ask includes a recommendation.
- Standing rules (example: post in a particular Slack channel without asking). Still asks before payments and deletions.
- Classifier checks important actions match the user's request; same safeguard as Claude and Claude Code.
- Can start projects/Claude Code sessions and message them without a permission card each time; auto mode checks each; Claude still asks about significant requests.
- 1Password sign-in in eligible countries; built-in password manager planned. Same usage limits as Claude and Claude Code.

## Facts (official safety, privacy and security page; stored copy retrieved 2026-11-26, still labelled research preview)
- Dedicated cloud VM browser, fixed commands; never sees passwords/cookies/tokens.
- Shows action, destination, content and all recipients before sensitive messages, payments, deletions.
- Trading securities, moving money between accounts, accessing someone else's account off-limits even if approved.
- Cannot set "don't ask me again" for paying/sending money, deleting an order, creating an account.
- Action check built on the Claude Code auto mode classifier, runs outside the model; separate sensitive-information classifier on outgoing messages.
- Purchases via one-time Link (Stripe) card.
- Inherits Claude account memory and connected apps; turning an app off in one place turns it off in both; disconnecting stops new access, learned info stays until memory reset.
- Caveats: classifiers will sometimes miss or over-flag; sign-in form can be imitated (phishing); penetration test of cloud browser and sign-in form running, not finished (as of that version).

## Secondary (SiliconANGLE 2026-12-10; The Rundown AI; Seoul Economic Daily 2026-12-11)
- Confirm availability, plans, regions, platforms, morning brief, payments/deletions still need approval. Rundown: first launched Oct 21, 2026 via US waitlist.
- Customer quote (Harvey) is vendor-sourced marketing, not used.

## Opinions (author)
- Standing rules are permission grants; fewer prompts make each one more important; reset memory on disconnect.
