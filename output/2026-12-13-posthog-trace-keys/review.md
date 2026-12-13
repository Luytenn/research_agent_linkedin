# Review

## Fact-check (fact-checker agent, each claim against its cited source)
27 claims checked. All numbers appear in cited sources; none contradicted; no invented sources.
Fixes applied after the check:
- Hook said all 329 keys were in LLM traces; PostHog lists three sources (wizard/SQL queries, customers' users' traces, own AI feature traces). Now "from query logs and AI traces".
- Added the data-warehouse step before the 14-day log/trace search.
- 321 customers: names/emails were "viewed", now worded that way, not part of the haul.
- LiteLLM sentence: restored CSA's hedging ("may have exposed", "in LiteLLM's account", "parts unconfirmed").
- Privacy mode: stated that content capture is on by default in PostHog SDKs (docs confirm).
- "Last week" replaced by exact dates (Dec 6-8).
Opinion lines are framed as the author's ("My read", "What I'd check").

## Checklist
- Accuracy: pass.
- Originality: pass. Own angle (observability as a credential store across PostHog, Braintrust, LiteLLM) and own checklist; one short attributed quote.
- Writing: pass. Hook first line, short paragraphs, 4-item checklist, question, 6 hashtags, 2,983 characters.
- Relevance: pass. AI agents, MCP, LLMOps security.
- Image: pass. 1920x1080 rendered locally with scripts/generate_image.py (exit 0); headline, subtitle, 5 chips and footer fit, no overlap.
- Sources: pass. Two primary PostHog sources, SecurityWeek, CSA research note. Third-party coverage of PostHog is thin (aggregators only), so the post relies on PostHog's own report for its incident facts.
