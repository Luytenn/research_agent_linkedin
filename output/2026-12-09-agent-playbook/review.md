# Review: 2026-12-09 Anthropic agent playbook

## Fact-check (fact-checker agent definition, against fetched primary sources)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Quote "Where deterministic rules are enough, we recommend writing code." | [1] | supported | verbatim |
| Published Dec 7, 2026; FDE process; one agent idea to production in large enterprises | [1] | supported | |
| Five phases, 13 steps | [1] | supported | step list confirmed |
| Prototype in days, production much longer, esp. regulated industries | [1] | supported | |
| Delay is access, expert review, risk sign-off | [1] | supported | |
| Rule out existing product, ML model, OR solver, plain code, single API call | [1] | supported | "classic ML model" = "ML model for prediction"; "optimization solver" = "OR solver" |
| Most common failure: agent for work that is fully deterministic once rules are written | [1] | partially | source calls it "a common failure"; post wording adjusted to "a failure they call out" |
| Start access and security reviews on day one; most schedule risk in that list | [1] | supported | |
| Acceptance criteria in writing before build; go-live close to mechanical | [1] | supported | |
| Evals from production snapshots; synthetic only for first prototypes | [1] | supported | |
| Shadow mode early, without acting on outputs | [1] | supported | |
| Owner before launch; regression evals on every change incl. model upgrades | [1] | supported | |
| 2024 "simplest solution possible ... only increasing complexity when needed" | [3] | supported | post paraphrases "when it pays for itself"; adjusted to "only when needed" |
No numbers without a source. No contradictions between [1] and [2].

## Checklist
- Factual accuracy: pass (after two wording fixes above)
- Originality: pass (own framing and selection; quotes attributed)
- Writing: pass (hook, short paragraphs, question, 5 hashtags, under 3,000 chars)
- Relevance: pass (AI agents, Claude, engineering practice)
- Image quality: pass (1920x1080, headline re-rendered to avoid a one-word orphan line; text fits)
- Sources: pass (primary + reputable secondary + Anthropic engineering post)

## Facebook publish
Attempted once 2026-12-09 16:18 America/Lima. Exit 1: Graph API HTTP 400, OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
