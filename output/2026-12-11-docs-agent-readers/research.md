# Research: agents now make most docs traffic on Mintlify, and Autopilot goes GA

Date (America/Lima): 2026-12-11
Topic selection: not covered in the last 30 days (no prior entry on documentation for agents, llms.txt or Mintlify in memory/topics.md). New on Dec 10, 2026: Autopilot GA plus a fresh agent-traffic figure reported by The New Stack.

## Facts (primary and secondary sources)
- Mintlify announced Autopilot general availability on Dec 10, 2026 (Mintlify blog). GA adds context from issue trackers, chat, wikis, support tools and any MCP server; Slack review with one-click approval of small fixes; launch-aware timing; auto-merge for update types a team has reliably approved, everything else waits for review. Autopilot signs its commits and never publishes a draft, an update with failing checks, or one with requested changes. Paid plans; a self-started run that drafts or revises costs 250 credits, runs that find nothing cost nothing. Git support: GitHub, GitLab, Azure Repos. On Mintlify's own docs, accepted updates went from 70% to 90% (no method or period given).
- The New Stack (Amanda Caswell, Dec 10, 2026): Mintlify says 80% of traffic to Mintlify-hosted docs now comes from AI agents, up from 12% a year earlier; coding agents such as Claude Code counted, training crawlers, AI search crawlers and search engines excluded. Mintlify powers docs for 20,000 companies. Every change goes through a PR. Sites with >20 Autopilot PRs merged 80%, >100 merged 88% in the last 30 days. Mintlify doesn't track PRs merged without edits. Rachel Stephens (RedMonk): agents "act on the information as written". Disclosure: TNS owner Insight Partners invests in Anthropic and LaunchDarkly.
- Mintlify data page (mintlify.com/data): agent traffic = server-side requests for docs content from a published AI user agent, or for markdown and llms.txt; human traffic measured in the browser on page load; agent share = agent requests / (agent requests + human page views), to be read as requests per page load, not a share of readers. Agent page reads on 12 Nov 2026: Claude Code 40%, ChatGPT and Codex 37%, Claude 10%, unattributed 13%. Jan to Nov 2026 growth: agents 30.4x, humans 1.4x.
- Mintlify midyear report (Jul 29, 2026): agent share 15.2% at the start of 2026 to 66% in July; 213M+ agent requests vs 105M human page loads in July; switching to Markdown routes can raise measured agent share with flat task volume; signatures don't prove origin; browser-UA agents count as human. Benchmark: 2,400 runs over 20 docs sites with Claude Code and Codex; llms.txt reduced error rates by almost 90%; chart shows average 404s per retrieval request 2.23 -> 1.42 -> 0.11 across conditions (caption doesn't map each value).
- Mintlify traffic classification docs: categorization uses the user agent string only; IP stored but not used; Markdown views count as agent traffic even with a browser-like UA; agents with a browser UA fetching HTML count as human.

## Contradictions and gaps
- TNS says the classifier uses user agent, verified IP ranges and Markdown requests; Mintlify's docs say only the user agent is used for categorization and IP is not used. Post avoids the IP claim.
- Merge rates differ: TNS 80%/88% (customer sites, last 30 days) vs Mintlify blog 70% -> 90% (Mintlify's own docs). Post doesn't cite merge rates.
- The 12% year-ago figure appears only in TNS; Mintlify's own report gives 15.2% at the start of 2026. Post attributes 12% to TNS coverage.
- The live homepage counter showed values between ~76% and ~82% across fetches; it is a live figure.

## Opinions
- Wang (CEO) expects docs accuracy to be checked like tests. Stephens on agents acting on docs as written. Post's own view: count requests per page load carefully, keep a review gate.
