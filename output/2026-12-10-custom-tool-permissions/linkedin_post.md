A server-side safety check is only as good as the client that reads its verdict.

On December 9, Anthropic added permission policies to custom tools in Claude Managed Agents (beta). You can now set "auto", where the server checks each call, or "always_ask", where each call waits for your approval. In July, a community guide could still say permissions stop at the tools the server runs, because "your application executes custom tools, so you already hold the decision."

That part has not changed. Claude never runs a custom tool: it emits the call, and your code runs it. So the server's verdict only protects you if your client acts on it. Each custom tool call event now carries evaluated_permission: allow means run it, ask means approve or deny first and run only if approved, deny means skip it.

The docs are blunt about the failure mode: older tool runners and environment workers can run denied calls. The tool runners in Python SDK 2.16.0+, TypeScript 1.16.0+ and Go 2.17.0+ handle the outcome for you, so upgrade before you set a policy.

Two details about "auto" to know before you rely on it:
- For custom tools, the server relies on the tool's name and description, so describe what the tool changes, not just what it is for.
- End-user text you relay in a user message counts as your intent and can lead the server to allow a call. Tool results do not count as intent, but they can still count as evidence that a condition you set is met.

And the sentence that should shape your design: "auto is not a human checkpoint." A denial under auto is final, and your client cannot override it. A call it allows runs without any person seeing it. If a tool moves money, deletes data or messages a customer, keep it on always_ask.

One housekeeping note: API responses now show always_allow on custom tools with no policy, so update the ant CLI before your next ant apply.

My takeaways:
- Treat evaluated_permission as an enforcement point in your code, and test that a denied call never executes.
- Write tool descriptions as risk statements.
- Use auto for routine tools and always_ask for irreversible ones.

Where do you draw the line between a server-side judgment and a human approval in your agents?

#AIAgents #Claude #AgentSecurity #SoftwareEngineering #DevTools

Sources:
1. Claude Platform release notes, December 9, 2026: https://platform.claude.com/docs/en/release-notes/overview
2. Permission policies, Claude Managed Agents docs: https://platform.claude.com/docs/en/managed-agents/permission-policies
3. Tools, Claude Managed Agents docs: https://platform.claude.com/docs/en/managed-agents/tools
4. Auto permission policy for Managed Agents (changelog, Sep 10, 2026): https://claude.com/changelog/managed-agents-auto-permission-policy
5. Rick Hightower, "Claude Managed Agents: Two Words Stand Between Your Agent and a Deleted Ledger" (Jul 19, 2026): https://rickhigh.substack.com/p/claude-managed-agents-two-words-stand
