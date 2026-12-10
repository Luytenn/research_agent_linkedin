# Review: 2026-12-10 agent revocation

## Fact-check (fact-checker procedure, each claim checked against the fetched source)
| Claim | Source | Verdict | Note |
|-------|--------|---------|------|
| Nearly 80% need more than an hour, or cannot stop a compromised agent | 1 | supported | "or lacked the capability entirely" |
| Released Dec 7; 2,551 leaders; nine countries; roles listed | 1 | supported | |
| 40.7% had an AI-agent security incident | 1, 2 | supported | |
| 53.3% deploy faster than they can secure | 1 | supported | |
| Only 33% have more than half of agents tied to a human owner | 1 | supported | release adds "with lifecycle controls" |
| 70% (>1 week to revoke) vs 22% (<1 hour) incident rates | 1, 2 | supported | |
| RSA sells agent identity products; no definitions given; correlation caveat | 2 | supported | Techzine editorial |
| RFC 8693 revocation propagation is implementation-specific | 3 | supported | Section 2.1 quote |
| Revoking original token does not by the standard kill derived tokens | 3 | supported | "no impact on the validity of the subject token"; linkage left to implementation |
| Per-action gateway checks, human approval for high-impact actions | 1, 2 | supported | RSA recommendation / Taylor via Techzine |
| Test what breaks on revocation | 2 | supported | Techzine closing advice |

No unsupported or contradicted claims. No numbers without a source.

| Check | Result | Notes |
|-------|--------|-------|
| Factual accuracy | pass | 11 claims, all supported. Image subtitle uses "8 in 10 surveyed orgs" to avoid overgeneralizing. |
| Originality | pass | Own synthesis: survey + RFC 8693 delegation gap + concrete drill. Short attributed quote only. |
| Writing | pass | Hook first line, short paragraphs, 4 bullets, question, 5 hashtags. 2,408 characters. |
| Relevance | pass | AI agents, security, engineering automation. |
| Image quality | pass | 1920x1080 local Pillow render; first subtitle wrapped an orphan word, re-rendered shorter; text fits. |
| Sources | pass | 1 primary vendor release, 1 standards doc, 1 trade press with independent critique. Vendor bias disclosed in the post. |

Limitations: survey methodology (dates, sampling) not public; full report not read, only the release.
