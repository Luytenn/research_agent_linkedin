# Research: HashiCorp CI bot accounts and exposed release-signing secrets (2026-12-12)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Significant, still-developing software supply chain incident (bulletin updated Dec 11; HCP Terraform still suspended). Category: Automation (CI/CD). Related but distinct from the Dec 11 Actions log secret scanning post (that covered masking bypass in general; this is a concrete incident about bot identities and branch-scoped secret access).

## Facts (from sources)
- Dec 5, 2026: two HashiCorp bot accounts, `hc-github-team-secure-vault-core` and `hashibot-web`, pushed `probe-*` branches to 12 hashicorp repositories (Aikido; BleepingComputer).
- Repos hit/probed include vault, packer, dev-portal, terraform-provider-azurerm/-google/-aws, very likely -hcp; consul, enos, go-discover, google-beta probed (Aikido). Credentials taken from at least six repos (BleepingComputer).
- Payloads: branch-push workflows with routine names (docs-check, docs-link-check), Go test files (zz_probe_*_test.go) dumping job environment; exfil via HTTP POST, lhr.life tunnels, webhook.site, workflow artifact, and public job logs with base64/hex-encoded values that GitHub masking does not catch (Aikido).
- Secrets that "appear to" have been exposed: HC_RELEASES_KEY_PROD/STAGING, SIGNORE_CLIENT_ID/SECRET, GitHub tokens, Terraform Registry sync token, Artifactory creds, Vercel API token for developer site, cloud CI creds (Aikido, hedged).
- Workflows ran on push "without touching the default branch"; Vault probe read eight repository secrets (Aikido).
- HashiCorp HCSEC-2026-64: Dec 7 first bulletin (activity identified Dec 5, releases restricted, IOCs); Dec 8 no evidence Signore1 key compromised or exfiltrated, no unauthorized successful release-signing Dec 4-8; Dec 9 unauthorized access in HCP Terraform, services suspended, self-managed products out of scope, providers/Vault plugins verified; Dec 11 small subset of customers impacted and notified, HCP Terraform still suspended, no restoration date.
- HashiCorp has not said how the attacker got in or whether the CI and HCP Terraform incidents are linked (Help Net Security).
- Customer actions per bulletin: review logs for IOCs, pin dependencies with lock files, official channels such as Terraform Registry, temporarily avoid automated upgrades.
- GitHub Docs: environment secrets only available to jobs that reference the environment; with required reviewers a job can't access them until approved; deployment branch/tag patterns limit which refs can deploy; required reviewers only in public repos on Free/Pro/Team.

## Opinions / interpretation (clearly ours or the source's)
- Aikido: the main risk is a future tampered release signed with stolen keys; pinned versions remain protected.
- Ours: bot accounts with write access deserve inventory and ownership; release secrets should be environment-scoped.

## Unknowns
Initial access vector, attribution, link between incidents, whether any stolen credential has been used.
