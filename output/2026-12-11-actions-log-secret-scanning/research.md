# Research: Secret scanning for GitHub Actions workflow logs (GA) vs encoded-secret exfiltration

Date: 2026-12-11 (America/Lima). Category: Automation.

## Why this topic
Not covered in the last 30 days. Earlier GitHub posts (2026-12-09 expiring user tokens, 2026-12-09 pull_request_target default block) were different changes. GA on 2026-12-08 is a new development relevant to engineering automation and CI security.

## Facts (primary sources)
GitHub Changelog 2026-12-08 (GA):
- Secret scanning flags supported secrets in Actions workflow logs, in addition to existing masking.
- Scans logs when a run completes; alerts filterable with `location:actions-logs`.
- Alerts don't remove credentials from logs. Masked values don't create alerts.
- Existing masking: job secrets, GITHUB_TOKEN, add-mask values, and recognized formats (classic/fine-grained PATs, Azure Storage/Cosmos DB keys, npm_ tokens, NuGet oy2 keys).
- GHEC with Secret Protection or Advanced Security; enterprise owners enable under Policies > Advanced Security; off by default; only repos with secret scanning on. Free public-repo scanning excludes logs.
- Only runs completing after enablement; no generic/custom/AI-detected secrets; private/internal repos capped at 10 alerts per secret type per workflow, closed alerts count; cap not applied to public repos.
GitHub Changelog 2026-11-09 (preview): same scope; validity checks for supported types; alerts persist after logs deleted; no notifications during preview; includes GHE.com data residency.
Wiz Research 2026-10-25 (Gheist): tracking from 2026-09-15; >13,500 planted branches from >850 compromised accounts; workflow prints secrets base32-encoded into its own log because masking only applies to verbatim values; downloads log via API and deletes run seconds later; no attacker domain to block; public repos protected by approval hold since 2026-07-28, private repos and GHES not; recommendations: rotate all secrets available to affected repos, deleting run/branch doesn't undo exposure, required reviewers on environments, OIDC scoped to protected branches/environments, GitHub Apps or short-lived fine-grained tokens, ephemeral self-hosted runners.

## Secondary / opinion
eWEEK 2026-12-08: corroborates GA details; notes GitHub's notes don't say whether the scanner detects Gheist-style encoded secrets; opinion: "An empty alert list is not proof that no credentials were exposed."

## Own analysis (labelled as opinion in post)
Pattern scanning targets accidental leaks; not a control against deliberately exfiltrating workflows. We do not claim the scanner fails on base32; we say GitHub doesn't state it detects encoded secrets.
