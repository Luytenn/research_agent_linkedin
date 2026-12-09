# Research: GitHub Actions blocks pull_request_target by default (2026-12-09)

## Why this topic
Not covered in memory/topics.md (last 30 days). Enforcement started 2026-12-02 and affects every public repo
using the trigger, including AI review bots that need secrets on fork PRs. Fits "software engineering automation".

## Facts (from sources)
- Enforcement began Wednesday 2026-12-02; date unchanged since the 2026-11-02 announcement, which itself moved
  enforcement from the originally planned 2026-11-02 to 2026-12-02. [1][2][5]
- Scope: public repositories on GitHub Free, Team and Enterprise Cloud. Private and internal repos not affected;
  GitHub Enterprise Server not included. An already configured event policy still applies. [1][2][5]
- Mechanism: a default Actions event policy blocks workflows triggered by pull_request_target unless an
  applicable policy explicitly allows them. It first ran in evaluate mode (runs continue, insights show what would
  be blocked). [1][3]
- Brownouts on 2026-11-09 and 2026-11-16, 16:00-18:00 UTC: blocked runs failed with an error annotation. [2][5]
- Rationale: pull_request_target runs in the base repository context and can access its secrets; untrusted fork
  code executed there can steal secrets or compromise the pipeline. [1][2][3]
- Recommended actions: check Policy insights; switch to pull_request where possible; otherwise allow the event in
  an event policy, scoped to specific workflow files, only after confirming no untrusted PR code runs with secrets
  or a privileged token. [1][2][4]
- pull_request runs the merge branch with a read-only token and secrets withheld (for fork PRs). Artifacts from
  workflow_run should be treated as untrusted. Do not check out/execute PR head code with secrets. [3]
- Event policies can be set at enterprise, organization or repository level and scoped to workflow paths. [4]
- Socket: "pwn requests" warned about since at least 2021; variants contributed to incidents involving Nx, PostHog
  and TanStack; Actions policies made free across all plans (17 Nov update). [5]

## Opinions (not used as facts)
- Socket: change is "a significant shift"; label-only workflows "may pose little of the risk". [5]
- AI Policy Desk (2026-11-06): AI review bots need API keys, so many relied on pull_request_target; per-tool
  recommendations (PR-Agent, Claude Code Action, GitHub Agentic Workflows). Used only as background, not cited
  for specific claims in the post.
- Post line "defaults that should have shipped years ago" is the author's opinion.

## Dropped / not used
- Whether evaluate mode is Enterprise Cloud only: control-workflow-execution docs (stored copy 2026-10-27) say so,
  Socket's 11-17 update says policies (incl. evaluation) became free on all plans. Conflicting, left out.
