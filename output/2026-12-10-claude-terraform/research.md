# Research: Claude Platform Terraform provider (beta)

Date: 2026-12-10 (America/Lima). Category: Claude / engineering automation.

## Why this topic
Not covered in memory/topics.md (no Terraform or infrastructure-as-code topic in the last 30 days). Launched 2026-12-03; relevant to teams moving Claude Managed Agents into normal IaC review flows. Other candidates checked and skipped: ML Kit Decisions API (already drafted in a separate run), QuickBooks in Claude (already drafted), Dec 9 async tools (fresh but narrower; candidate for a later run).

## Facts (primary: Anthropic docs)
- Release notes, 2026-12-03: Terraform provider launched in beta to manage Claude Platform resources as code. Organization resources: workspaces, service accounts, Workload Identity Federation issuers, federation rules. Managed Agents resources: agents, environments, vaults, skills. On Claude Managed Agents on Amazon Bedrock: agents, memory stores, memories. Source address `anthropics/anthropic`.
- Overview: requires Terraform 1.11+, the `ant` CLI, and Managed Agents access for agent resources. `anthropics/anthropic` is the only official source; a provider from another address could read your credentials. Beta: resource types and arguments can change; commit the lock file. Sign in with `ant auth login`; ANTHROPIC_API_KEY / ANTHROPIC_AUTH_TOKEN override a login.
- Behavior: Terraform stores all configured values in plain text in state, and plan output shows them (PR comments, CI logs); `sensitive` hides from plan only. For Managed Agents, state holds system prompts, custom tool schemas, memory content and skill files written as `content`. Exceptions: vault credential secrets and a deployment's GitHub repository token are write-only (never in state or plans); rotate via `_wo_version`. `deletion_protection` defaults to true; provider errors instead of destroying/replacing. Destroy archives agents (with deployments), workspaces (with Developer API keys), service accounts, federation rules permanently; deletes environments, skills (all versions), memories. Every agent change publishes a new version starting at 1; a session naming a version stays on it. Some backward-incompatible changes can ship in a minor version.
- Operations: commit `.terraform.lock.hcl`; encrypted, versioned, access-logged, access-controlled remote backend readable only by the applying pipeline; never commit .tfstate; treat saved plans as secrets; `ephemeral = true` for variables feeding write-only args; scheduled `terraform plan` and `plan -refresh-only` for drift.

## Secondary
- AlphaSignal (2026-12-03): consistent; adds managed-agents beta header auto-added, `platform = "bedrock"` (not used in post).
- i10x.ai: Registry 0.1.0 on 2026-12-03; author's own schema counts (33 resources, 69 data sources, 16 with deletion protection, 8 write-only args). Counts are the author's, not Anthropic's: not used.

## Opinions (mine, labeled as such in the post)
- Prompt edits as PRs with plan + pinned versions is the main value.
- Day-one setup list is my recommendation derived from the operations page.
