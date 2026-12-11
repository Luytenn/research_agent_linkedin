"Runs in your AWS account" is true for the tools, not for everything. The gap is where your design decisions live.

On December 1, AWS put Claude Managed Agents for Amazon Bedrock into preview: Anthropic's agent harness, operated by AWS, in 14 Regions, with no extra charge beyond models and AWS resources.

How the data splits, per the AWS docs:

- Tools and the code the agent runs: an AgentCore Runtime in your account (one container per session) or a tool runner you start.
- Orchestration, inference, session transcripts, events and memory stores: Amazon Bedrock, in an AWS service account. Encrypted at rest (your KMS key optional), kept until you delete them, not shared with Anthropic.
- Deleting a session does not remove files the tools wrote to S3, your runtime or other systems.

Preview limits to know before you build:

- No per-user isolation inside a project. Anyone with IAM permissions on a project can see, change and delete every agent, session and memory store in it.
- Storage mounted on a runtime is visible to every session of that runtime. AWS: share a writable folder only among sessions whose inputs you trust.
- Sessions act as an IAM role, not your end user. JWT on-behalf-of identity is private preview only.
- No vaults, Files API, Skills API, web_search or web_fetch. Credentials go in Secrets Manager, MCP servers behind an AgentCore Gateway.
- No session budgets: total token usage from events and interrupt yourself.
- CloudTrail records management events, but data events for session events and memories are not available yet. Tool calls appear as spans in CloudWatch traces, turned on per project.
- No customer audit rights until GA, and IAM action names can change.

My takeaway: the boundary is the project, so design projects like IAM accounts.
1. One project per team or trust level, never one shared "agents" project.
2. Three roles per session (caller, session role, tool runner), and no IAM or network write access for the tool runner.
3. A folder per session on shared storage, and your own budget check in the event loop.
4. Turn on traces before the first real session; earlier sessions have none.

Where would you draw the project boundary: per team, per app, or per data classification?

#Claude #AmazonBedrock #AIAgents #CloudSecurity #AWS

Sources:
1. Claude Managed Agents for Amazon Bedrock is now available in preview (AWS, 2026-12-01): https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/
2. Preview limitations (Bedrock docs): https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-limitations.html
3. Security (Bedrock docs): https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-security.html
4. Observability (Bedrock docs): https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-observability.html
