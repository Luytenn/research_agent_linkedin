Your Claude agent no longer has to sit idle while a long test run finishes. But your app now owns the waiting.

On December 9, Anthropic made async tools generally available on the Messages API, with a public beta in Claude Managed Agents.

How it works: when Claude calls a slow custom tool, your app answers at once with a tool_result whose status is "running" (plus a job ID). Claude keeps working: other tool calls, replies to the user. When the job ends, you send another tool_result with the same tool_use_id. If Claude has nothing else to do, it calls a new wait tool (wait_20261101) that you declare and answer.

The key detail is what the API does not do. Per the docs, it keeps no connection open, measures no timeout and does not track running calls. It reads call state only from the conversation. Your app tracks jobs, enforces max_wait_seconds and decides when a call is over.

So it is a state machine you have to get right:

• Keep the first running result short. Text that reads like an outcome can make Claude treat the call as done.
• One result per call per message, nothing after the final result.
• To give up on a job, send a "failed" result. It only tells Claude the call ended; stop the real work in your code.
• Late results land far from their call, which widens the window for prompt injection. Enforce approvals for risky steps (deploys, payments) in your own code and records, never from Claude's reading of a tool result.

Use it for minutes-long work: tests, builds, data jobs. For tools that return in seconds, the docs recommend ordinary results, since each late result costs another request and response.

Limits: custom tools only on the Messages API, not in batch requests, not HIPAA eligible. Check each model via the Models API (capabilities.async_tools.supported) instead of hardcoding a list.

My take: treat the agent loop like any distributed system. Idempotent jobs, explicit timeouts, audited approvals.

What is the slowest tool in your agent loop today?

#ClaudeAPI #AIAgents #Anthropic #SoftwareEngineering #DeveloperTools

Sources:
1. Claude changelog, Async tools now keep Claude working (Dec 9, 2026): https://claude.com/changelog/async-tools-keep-claude-working
2. Claude Platform release notes: https://platform.claude.com/docs/en/release-notes/overview
3. Async tools docs: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools
4. Make tool calls async: https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async
5. Manage async tool calls: https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-async-tool-calls
6. Handle async tool output safely: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-async-tool-output-safely
