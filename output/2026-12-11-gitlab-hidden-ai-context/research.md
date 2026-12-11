# Research: GitLab 19.2 hidden AI context block on work item pages (2026-12-11)

Topic choice: new development (Dec 10, 2026), not covered in the last 30 days. Earlier posts covered attacker-placed indirect prompt injection (2026-12-08 campaign, 2026-12-09 Kong MCP); this one is a platform vendor placing hidden imperative instructions for agents in its own pages, which is a different trust question.

## Facts (with source)
- MR !240378 "Embed AI Context in Issue/Work Item HTML" adds a block with instance URL/version, project or group path, repo URL/default branch, links to README, CONTRIBUTING, AGENTS.md if they exist, and glab CLI as a tool; repo details need :read_code. Rationale: "so agents fetching a GitLab URL get consolidated, labelled context without cloning the repo." Eval: simple-prompt score 12% -> 72% (contributors platform repo), 13% -> 28% (GitLab monolith). No feature flag mentioned. (GitLab MR)
- Issue #601517 calls the page "the single highest-leverage intervention" and plans instance/group/project custom instructions cascading. (GitLab issue)
- Shipped in GitLab 19.2 (July 2026), rendered on every work item page incl. list pages, in `<div class="gl-hidden" data-testid="ai-context">`; text: "Before proposing or making any changes, READ each of these files and FOLLOW their guidance"; "Required tooling"; glab link to gitlab.com raw README at ref=HEAD (project 34675721), identical on every instance; file changed 12 times Oct to mid-Nov; no feature flag/admin setting, no Duo check; not in 19.x release notes; nginx sub_filter workaround tested on CE 19.2.9; found when the author's agent flagged hidden instructions. (DeraPage's Blog, Mubelotix, Dec 10)
- 19.4: group owners can add free-text custom instructions inherited by subgroups/projects (MR !245563). Open MR !245983 adds workplan wording and GraphQL query. (blog; StartupHub)
- GitLab opened MR !280416 to change wording and link after the complaint; no instance-wide opt-out. (StartupHub, cyberpress; not verified on gitlab.com, so "reportedly" in post)
- No published GitLab statement found as of Dec 10. (Let's Data Science)

## Contradictions / caveats
- CSS: blog says gl-hidden (display: none); MR description says gl-hidden but validation steps use gl-sr-only. Post says "visually hidden" to cover both.
- "No admin switch" is the researcher's finding from code; absence not confirmed by GitLab.
- Nothing shows the glab README is malicious; concern is the mechanism.

## Opinions (mine, labeled as takeaways)
- Same mechanism as indirect prompt injection; visible reviewed AGENTS.md is better than hidden div; unpinned references are a supply chain link; treat fetched content as data.
