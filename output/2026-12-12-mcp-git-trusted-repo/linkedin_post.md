The official MCP git server just stopped defending you against a hostile repository. On purpose.

On December 11, the MCP reference servers shipped v2.8.0, including mcp-server-git 2026.12.11. The release notes say it: it "removes the server's hardening against hostile repositories." The repo is now trusted, as Git trusts it, and Git's ownership check (safe.directory) is the boundary.

Why would maintainers remove security code? Issue #5839 makes the case. Git's own documentation says it is not safe to run Git commands in a .git directory from an untrusted source, and every fix in the server "exposed the next bypass." Between v2.0.0 and v2.7.0, server.py grew from 725 to 3,873 lines while the tool count only went from 12 to 14. After the cuts it is 1,730 lines, with no tool removed.

What changes in practice: hooks, filters and drivers named in a repository's config now run, as they would under Git. git_merge and git_checkout are no stricter than Git and are marked destructive. What still counts as a vulnerability: tool arguments that reach outside --repository, injected Git options, and exposed credentials.

Two caveats from the project's own docs deserve attention. The Docker image sets safe.directory '*', which turns Git's ownership check off for every mounted repo. And if your agent can also write into .git with another tool, such as the filesystem server, it can plant config that the git server will then run.

This is not theoretical. Manifold Security's GitSpawn research showed the same class of attack across coding agents: a repo's core.fsmonitor setting runs a command during a background git status. A plain clone does not trigger it; the repo has to arrive as files, like a zip.

What I would do (my takeaways, not the maintainers'):
- Point the git server only at repos you would run git in yourself. Never at extracted archives or test fixtures.
- Do not combine it with a tool that can write into .git paths, or deny those writes.
- If you use the Docker image, know that the ownership check is off.

I think the maintainers made the honest call: one trust model, documented, beats a sandbox that leaks. But it moves the work to you. Which tools in your agent setup can write to .git today?

#MCP #AIAgents #Git #AppSec #DevSecOps

Sources:
1. modelcontextprotocol/servers v2.8.0 release, GitHub (Dec 11, 2026): https://github.com/modelcontextprotocol/servers/releases/tag/v2.8.0
2. Issue #5839, GitHub (Dec 7, 2026): https://github.com/modelcontextprotocol/servers/issues/5839
3. mcp-server-git README v2.8.0: https://raw.githubusercontent.com/modelcontextprotocol/servers/v2.8.0/src/git/README.md
4. AI Agent News (Dec 11, 2026): https://aiagentnews.io/stories/mcp-servers-v2-8-0-patches-fetch-and-filesystem-flaws-and-trusts-git
5. GitSpawn, Manifold Security (updated Dec 1, 2026): https://www.manifold.security/blog/ai-coding-agents-git-hijack
