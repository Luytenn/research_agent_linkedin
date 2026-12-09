Since December 2, GitHub Actions blocks pull_request_target by default in public repositories. If your AI review bot or labeler went quiet on fork PRs last week, this is probably why.

Why GitHub did it: pull_request_target runs in the context of the base repository and can read its secrets. When that workflow checks out or executes code from a fork, a stranger's pull request can steal tokens or poison your pipeline. These "pwn requests" have been a known risk for years, and Socket links variants of the pattern to supply chain incidents at Nx, PostHog and TanStack.

What changed: public repos on GitHub Free, Team and Enterprise Cloud now get a default Actions event policy that blocks the trigger unless a policy you configure explicitly allows it. Private and internal repos are not affected, and a policy you already had still applies. GitHub ran it in evaluate mode first, with brownouts on November 9 and 16, before enforcing it.

The part automation teams will feel: many AI code reviewers need an API key on fork PRs. The safer pull_request trigger runs with a read-only token and withholds secrets from forks, which is exactly why some bots were wired to pull_request_target in the first place.

What I would do this week:

• Open Policy insights for your org or repo and list the runs that were blocked.
• Move anything that does not need secrets to pull_request.
• Split the rest: handle untrusted PR code in one unprivileged job, keep secrets in another, and treat artifacts from workflow_run as untrusted input.
• Only then allow pull_request_target in an event policy scoped to the specific workflow files that need it, and only if they never execute PR code.

A blocked trigger is annoying. A leaked deploy token is worse. This is one of those defaults that should have shipped years ago.

Did the change break anything in your pipelines, and how did you fix it?

#GitHubActions #DevSecOps #SupplyChainSecurity #CICD #AIAgents

Sources:
1. GitHub Actions will block pull_request_target by default in affected public repositories, GitHub Changelog (2026-12-02): https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/
2. pull_request_target blocked by default December 2, GitHub Changelog (2026-11-02): https://github.blog/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/
3. Securely using pull_request_target, GitHub Docs: https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target
4. Controlling workflow execution, GitHub Docs: https://docs.github.com/actions/how-tos/administer/control-workflow-execution
5. GitHub to Block pull_request_target Workflows by Default Starting December 2, Socket (2026-11-05, updated 2026-11-18): https://socket.dev/blog/github-to-block-pull-request-target
