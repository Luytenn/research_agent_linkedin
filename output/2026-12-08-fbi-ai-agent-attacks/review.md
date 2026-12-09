# Review: FBI PSA on AI-agent-driven attacks

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | Every claim checked against the FBI PSA [1]; corroborated by [2][3]. Single-source numbers left out. |
| Originality | Pass | Own framing: PSA as design guidance for teams shipping agents. Quotes are short and attributed. |
| Writing | Pass | Hook first line, short paragraphs, 3 bullets, closing question, 5 hashtags, 2,848 characters. |
| Relevance | Pass | AI agents and engineering automation; distinct from the prompt-injection draft. |
| Image quality | Pass | 1920x1080, rendered locally; first render left a one-word last line, title shortened and re-rendered; text fits. |
| Source validity | Pass | Primary FBI/IC3 PSA plus three reputable outlets. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| PSA dated Dec 5 | [1] | Supported | Alert I-120526-PSA, 05 Dec 2026 |
| Since at least October 2026 | [1][3] | Supported | |
| "from reconnaissance through data exfiltration" | [1] | Supported | verbatim |
| Government, law enforcement, other critical infrastructure, worldwide | [1] | Supported | "organizations globally" |
| ARTEX open-source AI pentest framework, "a broader shift" | [1][2][3] | Supported | |
| CISA "numerous incidents" with agentic offensive frameworks | [4][2] | Supported | count not given |
| Password spraying, rapid API querying, accounts seconds apart | [1] | Supported | |
| Automated containment with review afterwards | [1][3] | Supported | |
| AI tools on untrusted data barred from payments/records/settings without human validation | [1] | Supported | verbatim in PSA |
| Short-lived task-scoped tokens | [1] | Supported | |
| Rate limits on high-impact APIs, alert on sequential lookups | [1] | Supported | |
| UA strings changeable; spoofed "security-scan" | [1][3] | Supported | |
| "Behaviour is a better signal than strings", "My take" | n/a | Opinion | labelled as author view |

## Facebook publish
Attempted once under the standing policy on 2026-12-08 20:18 (America/Lima). Exit code 1:
Graph API HTTP 400, OAuthException code 190, subcode 463, Page access token expired on 2026-12-08 16:00 PST.
Not retried. Status stays draft until a new FB_PAGE_ACCESS_TOKEN is set.
