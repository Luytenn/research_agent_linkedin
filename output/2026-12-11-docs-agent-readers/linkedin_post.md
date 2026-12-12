Mintlify says AI agents now make about 80% of the traffic to the documentation sites it hosts. Before you rewrite your docs for robots, check what that number counts.

On December 10, Mintlify made Autopilot generally available, an agent that drafts docs updates from code changes and connected tools. In The New Stack's coverage, the company said agent traffic to its hosted docs rose from 12% a year earlier to 80%, and that coding agents such as Claude Code are counted while training and search crawlers are not.

The denominator matters. Mintlify's own data page defines agent share as agent requests divided by agent requests plus human page views, and says to read it as requests per page load, not as a share of readers. One agent task can fetch many pages, while a human page view is only counted when a browser loads the page. Its July midyear report adds that moving agents to Markdown routes can raise the measured share even when the amount of work stays flat.

So the honest claim is narrower but still useful: agents now ask your docs for far more pages than people do. That changes what a doc bug costs. As RedMonk's Rachel Stephens put it to The New Stack, agents act on the information as written. A stale parameter name is no longer something a reader shrugs past. It becomes generated code.

The same midyear report ran 2,400 coding-agent tasks across 20 docs sites. Adding llms.txt cut error rates by almost 90%, and its chart shows average 404s per retrieval request falling from 2.23 to 0.11 across the setups tested. These are vendor numbers from one platform, so treat them as a direction, not a benchmark.

Practical steps for engineering teams:
- Serve each page as Markdown and publish an llms.txt index, generated from the same source as the HTML.
- Measure wasted fetches (404s, wrong pages), not just request volume.
- Treat docs like code. Autopilot opens pull requests and only auto-merges update types a team has reliably approved, and that same review gate is worth keeping whatever tool writes your docs.

Are you already tracking agent traffic on your docs, and has it changed what you review?

#AIAgents #DeveloperExperience #Documentation #ClaudeCode #SoftwareEngineering

Sources:
1. Autopilot is now generally available, Mintlify (Dec 10, 2026): https://www.mintlify.com/blog/autopilot-generally-available
2. AI agents now drive 80% of documentation traffic, The New Stack (Dec 10, 2026): https://thenewstack.io/mintlify-autopilot-docs-agents/
3. Mintlify docs data (definitions and agent breakdown): https://www.mintlify.com/data
4. The state of docs traffic: a 2026 midyear report, Mintlify (Jul 29, 2026): https://www.mintlify.com/blog/state-of-docs-traffic
5. Traffic classification, Mintlify docs: https://www.mintlify.com/docs/analytics/traffic-classification
