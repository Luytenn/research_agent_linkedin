# Research: Claude async tools (Messages API GA, Managed Agents beta)

Date: 2026-12-10 (America/Lima). Category: Claude / AI agents.

## Why this topic
Not covered in memory/topics.md in the last 30 days (no async tools topic). Launched 2026-12-09; flagged as a candidate by the previous run (2026-12-10 Terraform). Directly relevant to anyone building agent loops on the Claude API. Other candidates checked and skipped: Android Developers Blog posts (all already drafted: Android 18 beta, ML Kit Decisions, Porter, 17 QPR2, Vulkan, Play adaptive); Anthropic cryptography usage-policy change (Washington Times fetch failed, overlaps the 2026-12-09 crypto/P-256 draft).

## Facts (primary: Anthropic)
- Claude changelog (2026-12-09): async tools GA on the Messages API, public beta in Claude Managed Agents; app replies with tool_result `"status": "running"` and sends final result later; add `wait_20261101` tool; require Claude Opus 4.8 or newer; not available in batch requests or to some organizations and platforms.
- Release notes (2026-12-09): running tool_result, Claude keeps working, wait tool called when Claude has nothing else to do or say; check `capabilities.async_tools.supported` in the Models API; Managed Agents: set `async_tools` to `{"type": "enabled"}` at session creation. Same day: permission policies for custom tools in Managed Agents (`auto`, `always_ask`), pause an agent in self-hosted Managed Agents.
- Async tools overview: for custom tools that take minutes (test run, build, job on another system); for seconds-long tools use ordinary results since a late result costs another request and response; "The API keeps no connection open during a wait, measures no timeout, and doesn't report which calls are running. It reads a call's state only from the conversation." Not HIPAA eligible; ZDR eligible excluding covered models; message threads not ZDR eligible. Bedrock via InvokeModel only, not Converse, not GovCloud.
- Make tool calls async: wait tool `{"type":"wait_20261101","name":"wait","max_wait_seconds":600}` (1-86400, not enforced by the API, app applies the limit); late result reuses the same tool_use_id; keep first running result short (outcome-like text can make Claude treat call as finished); include job ID; one result per call per message; send nothing after the final result; statuses running/completed/failed; eligible only for custom tools defined in the request (not server tools, MCP connector tools, Anthropic-schema client tools like bash/text editor/memory/computer use, wait tool, programmatic tool calls).
- Manage async tool calls: progress updates as running results; to end a call send `failed` result ("This tool call was stopped before it finished. Its outcome is unknown."); a failed result does not stop the work itself.
- Handle async tool output safely: late results appear far from their call, raising prompt-injection risk; enforce approvals for risky steps (deploy, refund, payment) in your own code from your own records; treat all tool output as untrusted.
- Managed Agents async tools page: beta, header managed-agents-2026-04-01; agent writes scripts that call built-in, MCP and custom tools; ZDR and HIPAA not eligible.

## Secondary
- StartupHub.ai (2026-12-09): consistent; opinion framing "your app owns the agent loop"; reports a 20-minute test suite example attributed to Anthropic (not found in primary pages read; not used).
- DEV Community (Paul Lovelace, 2026-12-10): consistent; cites SDK versions Python 2.16.0 / TS 1.16.0 / Go 2.17.0 without primary link (not used; docs say "use the latest version").

## Opinions (mine, labeled in the post)
- Treat the agent loop like a distributed system: idempotent jobs, explicit timeouts, audited approvals.
