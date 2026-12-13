# Research: mcp-server-git now trusts the repository (2026-12-12, America/Lima)

## Topic selection
Not covered in the last 30 days: memory/topics.md has no entry on the MCP git server or MCP reference servers v2.8.0. Related past posts (Claude Code 2.1.346 .git planting risk, Kong MCP injection) are different products and angles. Released Dec 11, 2026, inside the news window.

## Facts (with source)
- v2.8.0 of modelcontextprotocol/servers (Dec 11, 2026) ships mcp-server-git 2026.12.11. Release notes: the release "removes the server's hardening against hostile repositories" (#5839); the repository is treated as trusted, as Git treats it; safe.directory is the boundary; "Point the server only at repositories you trust." [1]
- Still in scope as vulnerabilities: tool-call arguments reaching outside --repository, options injected into Git commands, credential exposure. [1][3][issue 5846]
- Behavior changes: repo-configured filters, drivers and hooks run as under Git; no minimum Git version (2.31/2.33/2.35 floors removed per #5846); LFS checked out as content; promisor-remote partial clones allowed; git_merge/git_checkout no stricter than Git and annotated destructiveHint: true (#5845/#5854). [1]
- Issue #5839 (maintainer cliffhall, opened Dec 7): Git's docs say it is not safe to run Git commands in a .git directory from an untrusted source; "each fix has exposed the next bypass"; v2.0.0 -> v2.7.0 server.py 725 -> 3,873 lines, git tests 2,794 -> 13,073, tools 12 -> 14. After cuts (PRs #5847-#5854, merged Dec 8): server.py 1,730 lines, tests 5,558, no tool removed or renamed. [2]
- README v2.8.0: "The Docker image sets safe.directory '*', which turns Git's ownership check off." --repository limits which repo a tool call can name; it does not make an untrusted repo safe. [3]
- Combined-tool risk (#5839 caveats, #5846 draft notes): an agent writing into .git with another tool such as the filesystem server can plant config the git server will run. [2]
- Same release also fixes mcp-server-fetch (GHSA-hv7x-73r7-c6pf) and filesystem 2.4.3 (GHSA-xchx-7969-4mm4). [4] (not used in post)
- Manifold Security GitSpawn (published Sep 1, modified Dec 1, 2026): coding agents run background git calls; core.fsmonitor in .git/config runs a command during index refresh; clone/fetch/pull do not trigger; repo must arrive as files (zip, shared drive, USB); Claude Code fixed core.fsmonitor in 2.1.196; Codex and Cursor patched. [5]

## Opinions / interpretation
- "The maintainers made the honest call" and the three takeaways are my opinion, labelled in the post.
- Secondary briefing (mindpattern.ai) suggested pinning pre-2026.12.11 versions; not used in the post because it is an outside suggestion, not maintainer guidance.
