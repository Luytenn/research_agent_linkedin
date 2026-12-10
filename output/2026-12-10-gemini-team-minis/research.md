# Research: Gemini agent minis give team agents their own identity and inbox (2026-12-10)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Related but distinct from the Microsoft Entra Agent ID post (2026-12-09) and the Claude workload authorization grants post (2026-12-10): this is the first broad launch where a team agent gets a normal work mailbox, which turns email into an input channel for the agent. Announced 2026-12-09.

Candidates considered and dropped: Kotlin Ecosystem Security Digest #1 (primary JetBrains page unreachable from this environment, secondary coverage only, could not verify CVE details); Anthropic pretraining-data misalignment post (alignment blog unreachable); Claude Explore and Security Center (admin features, low engineering relevance).

## Facts (from primary sources)
- Google Cloud (Kurian, 2026-12-09): "Starting December 9, the Gemini agent begins a phased global rollout across web and mobile"; organizations of every size; agent introduced two months earlier at Gemini at Work.
- Minis come in two forms. Personal minis "run on your behalf, access only the systems and data you grant them, and interact exclusively with you."
- Team minis: "its own verified corporate identity with zero default access to private emails, chats, or files"; "a dedicated email address (such as name@agents.yourcompany.com)"; own Workspace account; sees "only the specific folders, threads, and Chat spaces you explicitly share with it." Cloud Identity at launch, Entra ID support "rolling out soon".
- Both: "a visible agent badge, a designated human owner, live tracking in the agent registry, scoped least-privilege access, and human approval checkpoints before sensitive actions are taken"; actions "fully auditable".
- Minis "in preview now and will be rolling out over the next 10 days" (Cloud blog). Pichai: minis "in preview today".
- Model Armor "continuously screens inputs and outputs to mitigate against prompt injection and data leakage"; "Tool calls and actions are logged and attributed to the agent identity"; ephemeral micro-VM sandbox per task; Agent Gateway on outbound tool calls.
- Admins can opt in to Claude Opus 5.5 and Sonnet 5.5; OpenAI models in preview next week.
- Logitech quote: early testers "give each agent its own inbox and a seat in team chats, and we manage them the way we'd onboard a new hire."

## Reporting and analysis (secondary)
- Tech Times (2026-12-10): Google's launch posts do not say whether a team mini address accepts external email, or whether Model Armor screens mail a colleague forwards into scope. Notes Google's posts conflict on rollout order of personal vs team minis. Cites EchoLeak (CVE-2025-32711) as precedent for email-borne prompt injection; indirect prompt injection has no known complete fix. Reports team-mini creation off by default for enterprise orgs until admins enable it (not used in post; not in primary sources).
- The Next Web (2026-12-09): both mini types in preview, rolling out in waves; quote from Jamie de Guerre: "It only has what you and your team share with it."

## Opinions (mine, labeled in post)
- Agent-as-identity is the right model; the remaining risk is that every share is a grant and every shared thread is untrusted input.
- Practical steps: onboard like a service account, decide who may email it and test outsider mail, log shares as permission changes.

## Not used
- Vendor metrics (Knowledge Catalog 4x accuracy, token-volume figures, customer time savings): vendor claims, not relevant to the angle.
- Rollout-order details: sources conflict.
