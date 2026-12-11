# Review

Fact-check (fact-checker method, each claim checked against the cited source):

| Claim | Source | Verdict |
|---|---|---|
| Preview announced Dec 1, 14 Regions, no extra charge beyond models/resources | 1, 2 | supported (Regions counted from list) |
| Tools run in AgentCore Runtime in your account (one container per session) or your tool runner | 2, 5 | supported |
| Transcripts, events, memory stores in an AWS service account, kept until deleted, not shared with Anthropic, KMS optional | 2, 3 | supported (quotes) |
| Deleting a session doesn't remove files tools wrote | 3 | supported |
| No per-user isolation within a project; project IAM sees/changes/deletes all | 2, 3 | supported (quote) |
| Mounted storage visible to every session; share writable folder only among trusted-input sessions | 2, 3 | supported (quote) |
| Sessions act as IAM role; JWT on-behalf-of private preview only | 2 | supported |
| No vaults, Files API, Skills API, web_search, web_fetch; Secrets Manager; MCP via AgentCore Gateway | 2 | supported |
| No session budgets; total from events and interrupt | 2 | supported |
| CloudTrail management events by default; data events not available yet; tool calls as spans in CloudWatch traces, per project | 4 | supported |
| Sessions before traces turned on have none | 4 | supported |
| No audit rights until GA; IAM action names can change | 2 | supported |
| Three roles; no IAM/network write for tool runner | 3 | supported |

Takeaways are labelled as the author's opinion. No unsourced numbers. Source 5 (Claude article) dropped from the post's list to stay under 3,000 characters; kept in sources.md.

- Factual accuracy: pass
- Originality: pass (own angle: the project, not the account, is the isolation boundary; design checklist)
- Writing: pass (hook first line, short paragraphs, 2,888 characters including sources, 5 hashtags, question, references)
- Relevance: pass (Claude, agent infrastructure on AWS)
- Image quality: pass (1920x1080, checked visually, text fits)
- Sources: pass (4 primary AWS sources in post, Anthropic + 2 secondary cross-checks)

Facebook publish: failed, exit 1, Graph API OAuthException 190/463 (Page token expired 2026-12-08 16:00 PST). Not retried.
Note: the dry run (without --publish) crashes with KeyError: approval when only the standing policy applies; the --publish path is unaffected.
