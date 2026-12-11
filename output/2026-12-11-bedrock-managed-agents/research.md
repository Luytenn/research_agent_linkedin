# Research: Claude Managed Agents for Amazon Bedrock (preview)

Date (America/Lima): 2026-12-11

## Why this topic
Not covered in the last 30 days: memory/topics.md has Managed Agents OAuth grants (Dec 10) and async tools (Dec 10), but not the Bedrock preview (announced 2026-12-01, docs updated through December). Claude category, with a concrete data-boundary and IAM design angle for teams on AWS.

## Facts (from primary sources)
- AWS What's New, 2026-12-01: preview; "available in 14 AWS Regions across North America, South America, Europe, and Asia Pacific"; "There's no additional charge for Claude Managed Agents"; pay for models and AWS resources. Tools and code run in your AWS account; CloudTrail and CloudWatch for audit.
- Bedrock docs, Limitations: 14 Regions listed (us-east-1/2, us-west-2, ca-central-1, sa-east-1, Frankfurt, Ireland, London, Stockholm, Mumbai, Seoul, Singapore, Sydney, Tokyo). Tools run in an AgentCore Runtime in your account or a tool runner you start. web_fetch/web_search not available; MCP only via AgentCore Gateways; Skills API, Files API, vaults not available; budgets refused (total usage from span.model_request_end and send user.interrupt); user isolation "None within a project"; mounted storage visible to every session of the runtime; JWT/on-behalf-of "Available only in a private preview", session acts as its session role; audit rights "None during the preview"; IAM action names "Can change before general availability"; encryption at rest with AWS owned or customer KMS key; retention: transcripts, events, memory stores kept until deleted; creates not idempotent.
- Bedrock docs, Security: session data in an Amazon Bedrock service account managed by AWS; "Session content is not shared with Anthropic"; deleting a session does not remove files tools wrote; three identities (caller, session role, tool runner), separate role each; "Don't give the tool runner role IAM, network, or firewall write permissions"; "No per-user isolation in this preview... Anyone who can call the API with permissions on a project can see, use, change, and delete every agent, session, and memory store in it"; "Share a writable folder only among sessions whose inputs you trust."
- Bedrock docs, Observability: management events recorded by default; data events for session events/threads and memories "aren't available yet"; tool calls appear as spans in CloudWatch traces; traces need Transaction Search plus a delivery per project; sessions before traces were turned on have none.
- Claude article, 2026-12-02 (cross-check): AWS operates the service and is the data processor; Claude Platform on AWS differs (Anthropic operates and processes data); one container per session in AgentCore Runtime.
- TechRepublic, 2026-12-03 (secondary cross-check): same split; notes CloudTrail session start doesn't show later tool use.

## Opinions / interpretation (ours, labelled as takeaway in the post)
- The practical isolation boundary is the project; design projects like IAM accounts (per team or trust level), three roles, folder per session, own budget check, traces on before first session.

## Not claimed
- No adoption numbers, no customer names, no GA date. Pricing at GA unknown.
