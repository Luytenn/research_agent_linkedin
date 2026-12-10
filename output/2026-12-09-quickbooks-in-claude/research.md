# Research: QuickBooks in Claude, an agent that writes to the general ledger

Date (America/Lima): 2026-12-09
Category: Claude

## Topic selection
Not covered in the last 30 days (checked memory/topics.md on this branch and on all other run branches). Recent runs leaned on AI-agent security and research papers; this is a concrete, shipped agent integration that writes to a system of record, announced 2026-12-08. Android/Kotlin candidates on the Android Developers Blog (ML Kit Decisions, Porter, Android 18, QPR2, Vulkan, Play adaptive) were all already covered.

## Facts (from sources)
- Intuit press release, 2026-12-08 8:00 a.m. EST [1]: expanded Intuit + Anthropic partnership; from Dec 8 all US Claude users can connect the QuickBooks and Intuit Accountant Suite plugins; QuickBooks in Claude GA in the US via the Claude Marketplace, capabilities depend on QuickBooks plan; Accountant Suite in beta (US only).
- 500+ QuickBooks capabilities [1][2].
- Write path [1]: Claude works through the steps and prepares changes for review; Intuit Intelligence validates and carries them out; each change shown before it posts, saved only after approval ("every change is approved before it is recorded").
- New extension generates a traceable ID linking each QuickBooks change to the conversation: what Claude proposed, what Intuit's validation changed, what the customer approved [1].
- New MCP file-backed extension sends receipts, statements and bills directly to QuickBooks, not through the model [1].
- Anthropic does not use data retrieved through the plugin to train models [1][2].
- Beta since late October 2026: 85,000+ businesses, 80% repeat, 120,000+ reconciliations (company-reported) [1][2].
- Product page [2]: plugin built on MCP, bundles connector + skills; US only; all Claude plans; QuickBooks Online only (not Desktop); nothing saved until approved by default; deletions need approval by default; customer emails shown and approved before sending; changes dated on or before a closed date need approval to reopen; bank feed changes and finished reconciliations can be undone; change log; old connector renamed "[Retiring] Intuit QuickBooks", sunset early 2027; recommendation to disconnect it after migration because both together make Claude choose between duplicate tools.
- PYMNTS [3]: consistent; Intuit calls it the first time customers work directly in the general ledger through an AI partner; quotes from Intuit CTO Alex Balazs and Anthropic CTO Rahul Patil; February 2026 partnership via MCP integrations (TurboTax, Credit Karma, QuickBooks, Mailchimp).

## Opinions / company claims (not used as facts)
- Intuit: connected customers show higher adoption of payroll/payments and more upgrades (no numbers; not used).
- $1B annualized payment volume run rate, 62% connect a bank in first week (company metrics; not needed, not used).
- "Frontier AI for a five-person shop" (Anthropic CTO quote; not used).

## Editorial angle (mine)
The reusable pattern: model proposes, deterministic system-of-record code validates and commits, human approves, one ID ties the three together, files bypass the context window, duplicate tools removed on migration.
