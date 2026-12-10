Your agent's system prompt can now go through code review. It also lands in your Terraform state, in plain text.

On December 3, Anthropic put an official Terraform provider for the Claude Platform into beta. The source address is anthropics/anthropic, and it needs Terraform 1.11 or later plus the ant CLI for sign-in.

It covers two layers. Organization resources: workspaces, service accounts, Workload Identity Federation issuers and federation rules. Claude Managed Agents resources: agents, environments, vaults and skills. On Amazon Bedrock, it manages agents, memory stores and memories.

The useful part is the review loop. An agent bundles a model, a system prompt and tools, and every apply that changes it publishes a new server-side version. A session that names a version stays on it. So a prompt edit becomes a pull request, a terraform plan, and a version you can pin, instead of a click in a console.

The part to plan for is state. Anthropic's docs say state holds agent system prompts, custom tool schemas, memory content and inline skill files in plain text, and plan output shows the same values in CI logs and PR comments. Marking a value sensitive hides it from the plan, not from state. Only vault credential secrets and a deployment's GitHub token are write-only and never stored.

What I would set up on day one:
- Remote state that is encrypted, versioned, access-logged and readable only by the pipeline that applies it. Treat saved plans as secrets.
- Secret variables declared ephemeral; rotate by bumping the matching _wo_version argument.
- A committed .terraform.lock.hcl. The provider is beta, and some breaking changes can ship in a minor release.
- Only the anthropics/anthropic source. The docs warn a provider from another address could read your credentials.
- Respect deletion protection. It defaults to true, and destroying an agent archives it and its deployments permanently.

A scheduled terraform plan, plus plan -refresh-only, also tells you when someone changed an agent outside the pipeline.

Would you put production agent prompts in the same repo and state as the rest of your infrastructure, or keep them separate?

#ClaudeCode #AIAgents #Terraform #InfrastructureAsCode #DevOps #Anthropic

Sources:
1. Claude Platform release notes, December 3, 2026: https://platform.claude.com/docs/en/release-notes/overview
2. Terraform provider overview: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform
3. How the provider behaves (state, write-only, deletion protection, versions): https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform/behavior
4. Operations (lock file, state, drift): https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform/operations
5. AlphaSignal, "Anthropic Drops a Terraform Provider to Manage Claude Agents Like Infrastructure," December 3, 2026: https://alphasignal.ai/news/anthropic-drops-a-terraform-provider-to-manage-claude-agents-like-infrastructure
