# Research: Programmatic tool calling in GitHub Copilot (2026-12-11)

Topic choice: new development (GitHub Changelog, Dec 10, 2026), not covered in the last 30 days. Earlier posts covered Claude async tools and tool permissions, but not code-driven tool orchestration (programmatic tool calling / Code Mode).

## Facts (with source)
- GitHub Copilot public preview, off by default: the model writes a short JavaScript program run through a `run_program` tool; it chains dependent calls, loops, filters large outputs, returns only the final result. Copilot CLI v1.0.123+, Copilot app v1.7.0+, Copilot SDK v2.0.11+. Enable: CLI `/settings programmaticToolCalling on` (restart); app Settings > Experimental (new sessions only); SDK `tools.programmaticToolCalling.enabled`. All plans; Business/Enterprise follow org Copilot policies. Programs run locally in a restricted JavaScript environment in the Copilot runtime, no direct filesystem/network/shell access beyond Copilot's tools. "Every program and every tool call it invokes still goes through your normal permission prompts, hooks, and sandbox settings." No savings figures given. (GitHub Changelog, 2026-12-10)
- Claude API programmatic tool calling: Python in a code execution container; tools opt in via `allowed_callers`; strong fit for fan-out, large filterable results, agentic search; weak fit for strictly sequential calls (about 8% higher cost, no accuracy gain on sequential tau2-bench tasks); about 38% fewer billed input tokens on a 75-tool benchmark, 20-40% for 10-49 tools in production traffic; "measure your own workload". `allowed_callers` is guidance, not a security boundary; tool results returned to code as strings may contain code or instructions, validate them. Not ZDR/HIPAA eligible; not callable for MCP connector tools; Messages API only. (Claude Platform Docs)
- Anthropic engineering, 2025-11-24: average usage 43,588 -> 27,297 tokens, "a 37% reduction on complex research tasks"; internal knowledge retrieval 25.6% -> 28.5%, GIA 46.5% -> 51.2%; don't use for simple single calls or when Claude should see every intermediate result. (Anthropic Engineering)
- Cloudflare Code Mode, 2025-09-26 (Varda, Pai): "LLMs are better at writing code to call MCP, than at calling MCP directly"; V8 isolates, no Internet access, bindings hold credentials so code never sees API keys. (Cloudflare Blog)

## Contradictions / caveats
- Token savings differ by source and workload (37% research tasks; 38% / 20-40% in docs; GitHub gives none). Post cites only the 37% with attribution and says measure.
- Copilot programs are JavaScript; Claude PTC is Python. Post says so.

## Opinions (mine, labeled as takeaways)
- Fan-out/filtering is the sweet spot; sequential reasoning steps are not.
- Filtering in code can hide injected tool output from review; hooks should expect program-originated calls.
- Run it as an experiment with before/after token counts.
