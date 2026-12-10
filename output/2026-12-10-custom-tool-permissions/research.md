# Research: Claude Managed Agents permission policies for custom tools (2026-12-10)

## Why this topic
Released 2026-12-09 and not covered in the last 30 days. The 2026-12-10 async-tools draft mentioned it only as a same-day footnote. It is a practical security change for teams running agents: the server can now judge custom tool calls, but the client still executes them.

## Facts (primary sources)
- Release notes, 2026-12-09: "We've added permission policies to custom tools in Claude Managed Agents. Use `auto` to have the server check each call or `always_ask` to approve each one yourself. In your application, run only the calls that are allowed. API responses now show `always_allow` on custom tools with no policy, so update `ant` before your next `ant apply`." [1]
- Policies: `auto` (server allows, denies or asks), `always_ask` (each call waits), `always_allow` (no check). API defaults: agent toolset and custom tools `always_allow`; MCP toolsets `always_ask`. Beta header managed-agents-2026-04-01; not ZDR or HIPAA eligible. Updates apply only to sessions created afterward. [2]
- Custom tools: "Claude does not run a custom tool itself. It emits a structured request, your code runs the operation, and you return the result to the session." [3]
- Each `agent.custom_tool_use` event carries `evaluated_permission` (allow/ask/deny) and an `evaluation` object; under auto, `reason_code` (high_risk / indeterminate). [2]
- Client handling: allow = run and send result; ask = approve or deny first, run only if approved; deny = skip, agent gets a denied tool result. Also skip calls that closed before running (e.g. after an interrupt). [2]
- Warning: "Older tool runners and environment workers can run denied calls too, so update to the latest SDK version first." Tool runners in Python SDK 2.16.0+, TypeScript SDK 1.16.0+, Go SDK 2.17.0+ handle allow/ask/deny; app still sends confirmations for ask. [2]
- With auto on custom tools, "the server relies on the tool's name and description, so describe what the tool changes." [2]
- Intent: `user.message` events count as intent; tool results, fetched pages, MCP responses, inter-thread messages do not, but can influence later decisions. Relayed untrusted end-user input counts as intent. A tool result can count as evidence a condition in a user.message is met. [2]
- "`auto` is not a human checkpoint. No person reviews a call that the server allows, and its effects might not be reversible. If a person must review a tool's calls before they run, configure `always_ask` on that tool." [2]
- Denials under auto are final; `user.tool_confirmation` on a non-ask event returns 400. [2]
- Auto policy launched 2026-09-10 for agent and MCP tool calls. [4]

## Context / opinion (secondary)
- Rick Hightower, 2026-07-19, Part 5 of a 13-part guide: permissions then applied only to server-run tools; custom tools excluded because "Your application executes custom tools, so you already hold the decision". At that time two policy types (auto launched later). Used only as historical contrast. [5]

## Not used
- No adoption numbers or incidents found; none claimed.
- Bedrock default (auto or always_ask when no policy) noted but not used in the post.
