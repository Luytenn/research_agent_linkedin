# Review: 2026-12-10 Gemini agent team minis

## Fact-check (fact-checker procedure, each claim checked against the fetched source)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Dec 9 phased global rollout to organizations of every size | 1, 2 | supported | "Starting December 9 ... phased global rollout" |
| Minis are smaller coworker agents for recurring work | 2, 4 | supported | "specialized coworker agents" |
| Minis in preview | 1, 2, 4 | supported | |
| Personal minis: act for one person, only granted data, interact only with that person | 1 | supported | close paraphrase |
| Team minis: own Workspace account, verified corporate identity, address like name@agents.yourcompany.com | 1, 2 | supported | |
| Zero default access to private emails/chats/files; sees only shared folders/threads/Chat spaces | 1 | supported | |
| Guardrails list (badge, human owner, registry, least privilege, approval checkpoints) | 1 | supported | |
| Model Armor screens inputs/outputs for prompt injection | 1 | supported | |
| Tool calls logged and attributed to agent identity | 1 | supported | |
| Launch posts don't say whether address accepts external mail or whether forwarded mail is screened | 3 | supported | attributed to Tech Times; consistent with my own read of 1 and 2 |
| Indirect prompt injection has no known complete fix | 3 | supported | attributed context (NCSC) |

No unsupported or contradicted claims. No numbers without a source. Enterprise default-off claim (Tech Times only) and conflicting rollout order left out.

| Check | Result | Notes |
|-------|--------|-------|
| Factual accuracy | pass | 11 claims supported; secondary claims attributed. |
| Originality | pass | Own framing (inbox as attack surface, shares as grants, onboarding checklist); quotes short. Distinct from Entra Agent ID and workload grant posts. |
| Writing | pass | Hook first line, short paragraphs, 3 bullets, question, 5 hashtags. 2,773 characters. |
| Relevance | pass | AI agents, agent identity and security. |
| Image quality | pass | 1920x1080 local Pillow render, opened and checked; headline two lines, subtitle one line, chips and footer legible. First render had a one-word orphan line in the subtitle; shortened and re-rendered. |
| Sources | pass | 2 primary (Google Cloud, Google) + 2 trade press. |

Limitations: Google Workspace blog post on minis not located/read; external-email behaviour of team minis unknown.
