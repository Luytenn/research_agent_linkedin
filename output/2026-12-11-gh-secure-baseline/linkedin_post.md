Five free security settings, one CLI extension. And the same day, GitHub switched off a warning on dormant repos.

On December 8, GitHub Security Lab released gh secure, a free GitHub CLI extension. With admin access to a public repository, you run:

gh extension install GitHubSecurityLab/gh-secure
gh secure --yes --dry-run

The dry run lists what would change. Drop --dry-run to apply. It checks and enables five settings:
1. Branch protection (changes land through a reviewed pull request)
2. Private vulnerability reporting
3. Secret scanning with push protection
4. Dependabot alerts and security updates
5. Code scanning with CodeQL

It only touches repository settings, never your code. If you already use rulesets, it warns you before enabling legacy branch protection on top.

GitHub Security Lab calls it "a starting point, not a full security program", and the limits are worth knowing:
- Code scanning findings do not block merges unless you configure that separately.
- Push protection only stops supported secret types.
- A Dependabot PR still needs someone to review, test, merge and deploy it.
- A leaked key must be revoked or rotated. Deleting it from the latest commit leaves it in history.

The same day, a second change cut the other way. Dependabot alerts are now turned off on most github.com repositories with no activity in the past year. Alerts are archived, not deleted, and any push turns them back on. Exceptions: repos under an enforced security configuration that enables alerts, or an enterprise policy that stops repo admins changing them.

So the quiet library you published three years ago, still pulled in by other projects, may no longer warn you about a vulnerable dependency.

My takeaways:
- Run gh secure with --dry-run on every public repo you admin, and read the diff before applying.
- For dormant but used repos, decide on purpose: enforce alerts through a security configuration, or archive the repo and say so in the README.
- Settings drift. Re-check them on a schedule, not once.

When did you last audit the security settings of a repo you no longer touch?

#GitHub #OpenSource #DevSecOps #SoftwareSupplyChain #Dependabot

Sources:
1. The GitHub Blog, "Secure your repository in two minutes with gh secure" (2026-12-08): https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/
2. GitHubSecurityLab/gh-secure README: https://github.com/GitHubSecurityLab/gh-secure
3. GitHub Changelog, "Dependabot alerts now pause on inactive repositories" (2026-12-08): https://blog.github.com/changelog/2026-12-08-dependabot-alerts-on-inactive-repos-on-github-com-move-to-cold-storage-ga/
4. Help Net Security, "GitHub repository security gaps close in one pass with gh secure" (2026-12-09): https://www.helpnetsecurity.com/2026/12/09/gh-secure-github-repository-security/
