# Research: gh secure and Dependabot alerts on inactive repos (2026-12-11, America/Lima)

## Why this topic
Not covered in the last 30 days (memory/topics.md has no gh secure or Dependabot inactive-repo entry). Two GitHub changes from Dec 8 that both affect the security baseline of public and dormant repositories; practical for maintainers.

## Facts (from primary sources)
### gh secure (The GitHub Blog, Xavier René-Corail, GitHub Security Lab, 2026-12-08)
- Free GitHub CLI extension from GitHub Security Lab. Install: `gh extension install GitHubSecurityLab/gh-secure`; run `gh secure --yes`; `--dry-run` previews changes without applying.
- "With administrator access to a public repository, you can use gh secure to configure these five security features": branch protection, private vulnerability reporting, secret scanning with push protection, Dependabot alerts and security updates, code scanning with CodeQL.
- "`gh secure` does not change your source code, only the repository settings."
- "If the repo already has active rulesets, `gh secure` warns you before enabling legacy branch protection."
- Code scanning: "Findings show up as alerts. They don't block merges unless you configure that separately."
- Dependabot PRs: "maintainers still need to review, test, merge, and actually deploy it."
- "If a credential has already leaked, revoke or rotate it; deleting it from the latest commit isn't enough."
- "It's a starting point, not a full security program."
- No adoption statistics or figures on how many repos lack these settings.

### gh-secure README (GitHubSecurityLab/gh-secure, MIT)
- Flags: --repo, --yes, --dry-run, --version, --help; feature shorthands bp, vr, ss, dep, cs; all five by default.
- Needs authenticated gh and admin/maintainer permissions. Framed for public repositories; private-repo behavior not documented.
- Push protection covers "over 300 token types and patterns from more than 180 service providers" (not used in post).

### Dependabot alerts now pause on inactive repositories (GitHub Changelog, 2026-12-08)
- "GitHub now turns off Dependabot alerts on most repositories with no activity in the past year." Activity = push to any branch/tag, repo creation, enabling Dependabot alerts.
- Existing alerts archived, not deleted; any push or re-enabling in settings restores them and restarts the clock.
- Exceptions: enforced security configuration that enables Dependabot alerts; enterprise policy that doesn't let repo admins enable/disable alerts. Not GHES.

### Help Net Security (2026-12-09)
- Secondary coverage confirming the five settings, two commands, dry run, ruleset warning, limitations; notes push protection only covers supported secret types and deleted keys stay in history.

## Opinions / own analysis (labelled as such in the post)
- Dormant but still-depended-on libraries may stop surfacing vulnerable dependencies (inference from the changelog, phrased as "may").
- Recommendations: dry run first, decide deliberately for dormant repos (enforce via security configuration or archive), re-check settings on a schedule.
