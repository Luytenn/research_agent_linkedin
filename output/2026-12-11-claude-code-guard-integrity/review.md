# Review

Fact-check (fact-checker agent definition applied; every claim checked against the cited Anthropic page):

| Claim | Source | Verdict | Note |
|---|---|---|---|
| 2.1.346 released December 11 | changelog | supported | |
| Auto mode checks Claude's edits to scripts run by PreToolUse and PermissionRequest hooks | changelog | supported | verbatim |
| Command hooks run outside the sandbox with the user's access | sandboxing overview, sandbox reference | supported | |
| Sandbox on macOS and Linux keeps Claude Code's own program read-only; npm ci / update outside sandbox | changelog | supported | |
| Linux breaking: system bwrap and socat used even if others first on PATH; sandbox.bwrapPath / socatPath | changelog | supported | "managed" settings |
| bwrap and socat "are the sandbox" | sandbox setup (two packages on Linux) | partially | interpretive shorthand; bwrap enforces isolation, socat relays the network proxy. Kept as plain-language framing |
| Sandboxed writes to .claude settings, .mcp.json, .git/hooks, .git/config can fail inside the project | sandbox reference | supported | |
| Auto mode routes protected-path writes to the classifier | permission modes | supported | |
| Bash sandboxing isn't a security boundary; malicious repo example; container or VM | sandboxing overview | supported | |
| Sandboxed command can write parts of .git; planted files can run outside the sandbox when you, Claude Code or CI run git | sandbox reference | supported | |

No numbers beyond the version number. No unsupported claims. The rationale for the changes is not stated by Anthropic and the post does not claim one.

- Factual accuracy: pass
- Originality: pass (own angle: the enforcement layer must sit outside what the agent can write; checklist)
- Writing: pass (hook first line, short paragraphs, 2780 characters including sources, 5 hashtags, question, references)
- Relevance: pass (Claude Code, agent security, engineering automation)
- Image quality: pass (1920x1080, checked visually; first render's subtitle said "locks hook scripts", which overstated the change, so it was re-rendered with "checks hook script edits")
- Sources: pass (release notes plus official docs; all first-party, noted as a limitation)

Facebook publish: failed, exit 1, Graph API OAuthException 190/463 (Page token expired 2026-12-08 16:00 PST). Not retried.
Note: the dry run (no --publish) crashes with KeyError 'approval' when publishing runs under the standing policy, because the dry-run branch reads meta["approval"]. The publish path is unaffected. Script not changed in this run.
