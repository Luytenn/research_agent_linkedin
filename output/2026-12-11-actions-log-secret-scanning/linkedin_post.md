GitHub will now flag secrets that leak into Actions workflow logs. Know what it catches before you lean on it.

On December 8, secret scanning for GitHub Actions workflow logs became generally available (it entered public preview on November 9). When a run completes, GitHub scans its log for supported provider patterns and opens an alert you can filter with location:actions-logs.

The fine print:
- Enterprise Cloud with Secret Protection or Advanced Security only, and an enterprise owner must turn the policy on. Off by default.
- Only runs that finish after you enable it. No backfill.
- Provider patterns only. Generic patterns, custom patterns and AI-detected secrets are out of scope.
- Private and internal repos: at most 10 alerts per secret type per workflow, closed alerts included.
- An alert does not remove the credential from the log.

Now compare that with Gheist, the campaign Wiz Research documented on October 25. Using stolen tokens, attackers planted more than 13,500 branches across 850+ accounts. The workflow printed secrets into its own log encoded in base32, because Actions masks secrets only when they appear verbatim. It then pulled the log through the GitHub API and deleted the run seconds later. No attacker domain, no outbound connection to block.

Pattern scanning catches the accidental leak: a debug echo, a verbose CLI, a test that dumps its environment. Worth having, but not a control against a workflow written to exfiltrate. GitHub's notes do not say it detects encoded secrets, so do not assume it does.

What I would do this week:
1. If you have the license, enable the policy and review location:actions-logs alerts weekly.
2. Treat an empty alert list as "no known pattern found", not "no exposure".
3. Put real controls in front of secrets: required reviewers on production environments, OIDC trust scoped to protected branches, short-lived tokens, ephemeral self-hosted runners.
4. If a secret did reach a log, rotate it. Deleting the run or the branch does not undo the exposure.

Which one does your pipeline rely on today: masking, scanning, or keeping secrets out of reach of untrusted workflows?

#GitHubActions #DevSecOps #CICD #SecretsManagement #SoftwareSupplyChain

Sources:
1. GitHub Changelog, "Secret scanning for GitHub Actions workflow logs is generally available" (2026-12-08): https://blog.github.com/changelog/2026-12-08-secret-scanning-alerts-for-github-actions-workflow-logs/
2. GitHub Changelog, "Secret scanning detects secrets in GitHub Actions workflow logs" (2026-11-09): https://blog.github.com/changelog/2026-11-09-secret-scanning-detects-secrets-in-github-actions-workflow-logs/
3. Wiz Research, "Gheist: Attempted Scaled Abuse of Stolen GitHub Tokens Stumbles" (2026-10-25): https://wiz.io/blog/gheist-attempted-scaled-abuse-of-stolen-github-tokens-stumbles
4. eWEEK, "GitHub Can Now Flag Secrets in Actions Logs, but There's More to Turn On" (2026-12-08): https://www.eweek.com/news/github-actions-secret-scanning/
