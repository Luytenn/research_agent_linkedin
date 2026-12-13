# Review: 2026-12-12 mcp-server-git trusts the repository

## Fact-check (fact-checker agent definition, applied against primary sources)
| Claim | Source | Verdict |
|---|---|---|
| v2.8.0 shipped Dec 11 with mcp-server-git 2026.12.11 | [1], [4] | supported |
| Release "removes the server's hardening against hostile repositories" | [1] | supported |
| Repo trusted as Git trusts it; safe.directory is the boundary | [1], [3] | supported |
| Git docs: not safe to run Git in an untrusted .git directory | [2] (quoting Git docs) | supported |
| "each fix has exposed the next bypass" | [2] | supported |
| server.py 725 -> 3,873 lines (v2.0.0 -> v2.7.0), tools 12 -> 14; 1,730 after, no tool removed | [2] | supported |
| Hooks, filters, drivers in repo config now run | [1], [3] | supported |
| git_merge/git_checkout no stricter than Git, marked destructive | [1] | supported |
| Still vulnerabilities: args outside --repository, injected options, credential exposure | [1], #5846 | supported |
| Docker image sets safe.directory '*', ownership check off | [3] | supported |
| Another tool writing to .git can plant config the git server runs | [2], #5846 | supported |
| GitSpawn: core.fsmonitor runs during background git status; clone doesn't trigger; repo arrives as files | [5] | supported |
Takeaways and the closing judgment are opinion, labelled as such ("my takeaways, not the maintainers'", "I think").

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | pass | 12 factual claims supported; no unsourced numbers. |
| Originality | pass | Own framing (one documented trust model vs leaky sandbox; work moves to the user); quotes short and attributed. |
| Writing | pass | Hook first line, short paragraphs, 3 takeaways, question, 5 hashtags, 2,888 characters (< 3,000). |
| Relevance | pass | AI agents, MCP, engineering automation security. |
| Image quality | pass | 1920x1080 rendered locally (exit 0); headline two lines, subtitle, chips and footer fit. |
| Source validity | pass | Three primary (release, issue, README), two secondary. |

Facebook publish: attempted once, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried.
