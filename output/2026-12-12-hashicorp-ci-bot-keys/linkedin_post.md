Two of HashiCorp's own bot accounts pushed code that, per Aikido Security, appears to have exposed its release-signing credentials.

On December 5, per Aikido's analysis of run logs and branch history, the accounts hc-github-team-secure-vault-core and hashibot-web pushed probe-* branches to 12 hashicorp repositories, including Vault, Packer and the AWS, Azure and Google providers. The branches carried routine-looking workflows and Go test files that read CI secrets and posted them to tunnels and webhooks, or printed them to job logs in base64 or hex, which GitHub's masking does not catch. Aikido says the exposed secrets appear to include production and staging release keys, signing-service client credentials, GitHub tokens and a Vercel token for the developer site.

HashiCorp's bulletin (HCSEC-2026-64) says it found no evidence that its Signore1 signing key was exfiltrated, no unauthorized successful release signing between December 4 and 8, and no tampered published releases. A December 9 update added unauthorized access in HCP Terraform, and the service was suspended. As of December 11 a small subset of customers was affected and notified, the service remains offline, and HashiCorp has not said how the attacker got in or whether the two incidents are linked.

Beyond HashiCorp: per Aikido, no default branch was touched. A push to a throwaway branch was enough, because repository secrets were readable by the workflow that branch defined. Bot accounts with write access carry the reach of your release pipeline, with less scrutiny than a human maintainer.

What I'd check this week:
- Release and signing secrets belong in a GitHub environment restricted to selected protected branches or release tags (that really have protection rules), ideally with required reviewers, so a workflow on a random branch can't read them.
- Inventory bot and automation accounts: who owns each one, what it can push, and whether its commits are signed.
- If you consume HashiCorp software, follow the bulletin: pin dependencies with a committed .terraform.lock.hcl, get providers only from official channels, pause automated upgrades, and review your activity logs.

Could any bot account in your org push a workflow that reads your release keys?

#SoftwareSupplyChain #GitHubActions #DevSecOps #Terraform #CICD

Sources:
1. HashiCorp, HCSEC-2026-64 (Dec 7, updated Dec 11): https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844
2. Aikido Security (Dec 7, updated Dec 10): https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk
3. BleepingComputer (Dec 7): https://www.bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software/
4. Help Net Security (Dec 10): https://www.helpnetsecurity.com/2026/12/10/hashicorp-hcp-terraform-breach-service-suspended/
5. GitHub Docs: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments
