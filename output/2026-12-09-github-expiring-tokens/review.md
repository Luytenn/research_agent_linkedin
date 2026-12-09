# Review: 2026-12-09 GitHub expiring user tokens

## Fact-check (fact-checker definition, applied inline against each cited source)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| From Jan 5, 2027, new GitHub Apps/OAuth apps support only expiring user tokens | [1] | supported | verbatim |
| Announced Dec 4 | [1] | supported | |
| Expiring was default; opt-out at registration removed | [1] | supported | |
| GitHub.com and GHE.com; existing apps/tokens unaffected | [1] | supported | |
| Non-expiring token usable indefinitely if leaked | [1] | supported | verbatim rationale |
| 50,000+ credentials, 19,000+ hosts, 400 orgs, ten days | [4] | supported | CloudSEK via BleepingComputer |
| Haul included GitHub access tokens and Claude Code OAuth tokens; AI used to validate/rank | [4] | supported | |
| ghu_ access token 8 hours; ghr_ refresh 6 months | [2][3] | supported | |
| Refresh is single-use; returns new pair, old pair invalid | [2] | supported | verbatim |
| POST login/oauth/access_token, grant_type=refresh_token, client_secret except device flow | [2][3] | supported | |
| OAuth apps: offline_access per sign-in or require globally; existing tokens stay; users re-sign-in | [3] | supported | |
| Concurrent refresh logs users out | [2] (inference) | editorial | follows from single-use rotation; framed as advice |

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing and engineering takeaways, no copied text beyond the short quoted rationale paraphrase)
- Writing: pass (hook first line, short paragraphs, 2,968 characters, 5 hashtags)
- Relevance: pass (GitHub automation, agent credentials)
- Image quality: pass (1920x1080; first headline wrapped with a one-word orphan, re-rendered with a shorter headline; three balanced lines, subtitle two lines, chips and footer fit)
- Sources: pass (1 primary changelog, 2 primary docs, 1 reputable security outlet)

Result: ready as draft.
