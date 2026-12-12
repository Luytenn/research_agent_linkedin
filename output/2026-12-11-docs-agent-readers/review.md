# Review: 2026-12-11 Agents now fetch most of your docs (Mintlify)

Fact-check table (fact-checker definition applied inline):
| Claim | Source | Verdict |
|---|---|---|
| ~80% of traffic to Mintlify-hosted docs from AI agents | TNS (Mintlify claim); homepage counter ~76-82% | supported (vendor figure, attributed) |
| Up from 12% a year earlier; coding agents counted, training/search crawlers excluded | TNS | supported (attributed to TNS coverage) |
| Autopilot GA Dec 10, drafts updates from code and connected tools | Mintlify blog | supported |
| Agent share = agent requests / (agent requests + human page views), requests per page load not share of readers | mintlify.com/data | supported |
| Human page view counted on browser page load | data page; midyear report | supported |
| Markdown routes can raise measured share with flat work | Midyear report | supported |
| Agents act on information as written (Stephens) | TNS | supported (paraphrase of quote) |
| 2,400 tasks, 20 docs sites; llms.txt cut error rates almost 90% | Midyear report | supported |
| 404s per retrieval request 2.23 -> 0.11 across setups tested | Midyear report chart | partially (caption doesn't map values to conditions; post says "across the setups tested", not "llms.txt alone") |
| Autopilot opens PRs; auto-merges only update types the team has reliably approved | TNS (PRs); Mintlify blog (auto-merge) | supported |

Dropped: TNS's "verified IP ranges" (contradicted by Mintlify docs), merge rates (inconsistent between sources), "millions saved" (internal estimate).

- Factual accuracy: pass. Every number attributed to Mintlify or TNS; vendor caveat stated in the post.
- Originality: pass. Own angle (the denominator: requests per page load, not readers) and engineering takeaways.
- Writing: pass. Hook first line, short paragraphs, 3 bullets, question, 5 hashtags, 2,807 characters.
- Relevance: pass. AI agents, coding agents, engineering automation.
- Image quality: pass. 1920x1080, headline on two lines, subtitle on two lines (last word wraps), chips and footer fit.
- Sources: pass with caveat. One independent outlet plus four vendor pages; no independent replication of the traffic figures exists.
- Facebook publish: failed, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried.
