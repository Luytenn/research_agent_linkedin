Programmatic tool calling just reached GitHub Copilot. Anthropic's own numbers show it can save 38% of input tokens on one agent, or cost about 8% more on another.

On December 10, GitHub put programmatic tool calling into public preview for Copilot CLI, the Copilot app and the Copilot SDK. Instead of going back to the model after every tool call, the model writes a short JavaScript program, Copilot runs it through a run_program tool, and only the final result comes back. Loops, dependent calls and filtering of large outputs happen in code, not in the context window.

The idea is not new. The Claude API lists programmatic tool calling as stable: you mark a tool with allowed_callers and Claude calls it from Python in the code execution container. OpenAI documents the same pattern with JavaScript in an isolated V8 runtime. Three vendors now agree on the shape.

The useful part is when it pays off. Anthropic's docs report, from internal evaluations:
- about 38% fewer billed input tokens on a 75-tool project-management agent, with no change in accuracy
- typical savings of 20 to 40% on production requests with 10 to 49 tool definitions
- on τ²-bench, where each turn makes one or two sequential calls, unchanged scores and roughly 8% higher cost

So it fits fan-out work (check 50 endpoints, look up 20 records) and big outputs you can filter before the model sees them. It is a weak fit for strictly sequential reasoning, a handful of small calls, or steps that need a human between them.

Security stays your job. In Copilot, each program and each tool call it makes still goes through your normal permission prompts, hooks and sandbox settings. Anthropic warns that allowed_callers is not a security boundary and that tool results are strings that may carry code. OpenAI recommends checking arguments on every call and keeping approval for high-impact actions.

My takeaways:
- Measure billed input tokens with and without it on real traffic before turning it on everywhere.
- Return compact, documented JSON from your tools; the program has to parse it.
- Keep writes and approval-sensitive tools direct-only.

Copilot's preview is off by default: /settings programmaticToolCalling on in the CLI (v1.0.123+), Settings > Experimental in the app (v1.7.0+), or tools.programmaticToolCalling.enabled in the SDK (v2.0.11+).

Which of your agent workflows is fan-out enough to benefit?

#AIAgents #GitHubCopilot #Claude #DeveloperTools #SoftwareEngineering

Sources:
1. GitHub Changelog, "Programmatic tool calling in GitHub Copilot" (Dec 10, 2026): https://github.blog/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/
2. Claude Platform Docs, "Programmatic tool calling": https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
3. OpenAI API Docs, "Programmatic tool calling": https://developers.openai.com/api/docs/guides/programmatic-tool-calling
