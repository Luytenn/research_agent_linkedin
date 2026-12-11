# Research: Programmatic tool calling reaches GitHub Copilot (2026-12-11)

## Why this topic
GitHub shipped programmatic tool calling to Copilot CLI, app and SDK on 2026-12-10. Not covered in memory/topics.md
(the 2026-12-10 "Claude async tools" post is a different feature). With Claude and OpenAI already documenting the
same pattern, the news is that the approach is now cross-vendor, and Anthropic's docs publish when it saves and when it costs.

## Facts
GitHub Changelog (2026-12-10):
- Public preview for Copilot CLI, Copilot app and Copilot SDK; opt-in, off by default; all Copilot plans; Business/Enterprise follow org Copilot policies.
- Model writes a short JavaScript program run via a `run_program` tool; can chain dependent calls, loop, filter large outputs, return only the final result.
- Programs run in a restricted JavaScript environment with no direct filesystem, network or shell access beyond Copilot's existing tools.
- Each program and each tool call it makes still goes through normal permission prompts, hooks and sandbox settings.
- Opt in: CLI v1.0.123+ `/settings programmaticToolCalling on` (or Behavior in /settings) then restart; app v1.7.0+ Settings > Experimental (new sessions); SDK v2.0.11+ `tools.programmaticToolCalling.enabled = true`.

Claude Platform Docs (programmatic tool calling, status stable):
- Claude writes code in the code execution container that calls tools marked `allowed_callers: ["code_execution_20260120"]`; tools exposed as async Python functions; `caller` field on tool_use blocks.
- BrowseComp/DeepSearchQA: +11% average performance with 24% fewer input tokens (with dynamic filtering).
- Internal evals: ~38% fewer billed input tokens on a 75-tool project-management benchmark, no accuracy change; τ²-bench unchanged scores, ~8% more cost; production traffic with 10-49 tools: typical 20-40% savings.
- Strong fit: fan-out, large filterable results, agentic search. Weak fit: strictly sequential workflows, few small calls, tools needing user feedback between calls.
- `allowed_callers` is "not a hard API-level block"; "Do not rely on allowed_callers as a security boundary." Tool results are strings; validate external results (code injection risk).
- Pending programmatic call times out after ~4 minutes; containers expire after 30 days; not ZDR-eligible.

OpenAI API Docs (programmatic tool calling):
- Model writes and runs JavaScript that coordinates tools; `programmatic_tool_calling` hosted tool, `allowed_callers` direct/programmatic.
- Fresh, isolated V8 runtime; no Node.js, network, filesystem, subprocesses or persistent state.
- Check arguments and permissions on each call even when a program makes it; app-level approval for high-impact actions; recommends direct calling for adaptive search, writes, approval-sensitive actions.

## Opinions (ours, labelled in the post as takeaways)
- Three vendors converging on the same shape; measure before enabling; keep writes direct-only.

## Not used
- No independent benchmark of Copilot's implementation found; Copilot's changelog gives no numbers, so the post quotes only Anthropic's figures and attributes them.
