GitHub Copilot can now write a small program to call its own tools, instead of asking the model after every single call. It is a public preview, off by default, and it is not a free win.

On December 10, GitHub shipped "programmatic tool calling" in the Copilot CLI (v1.0.123+), the Copilot app (v1.7.0+) and the Copilot SDK (v2.0.11+). The model writes a short JavaScript program, runs it through a run_program tool, chains dependent calls, loops and filters, and hands back only the final result.

The idea is not new. Cloudflare argued in 2025 that models write code against an API better than they emit tool calls. Anthropic's Claude API has offered programmatic tool calling with Python in a code execution container, and Anthropic reported a 37% token reduction on complex research tasks. Copilot bringing it into a mainstream coding agent is the news.

Why it matters: every tool result you read in a loop costs a model round trip and context. A program that checks 50 files and returns 3 lines keeps the other 47 out of the context window.

Where it does not help: Anthropic's own docs report about 8% higher cost with no accuracy gain on strictly sequential tasks, where each step depends on the model reasoning over the last result. Fan-out and filtering are the sweet spot.

What I would check before turning it on:
• Permissions still apply per call. GitHub says every program and every tool call it invokes goes through your normal permission prompts, hooks and sandbox settings. Expect your hooks to see calls that come from a program, not only from the model.
• Tool output is still untrusted input. Anthropic warns that results come back to the code as strings that may contain code or instructions. Filtering in a program can hide an injected line from review.
• "Code only" routing is not a security boundary. In the Claude API, allowed_callers is guidance, and your client must still handle a direct call to any tool you define.
• Measure it on your own workflows. GitHub gives no savings figures; Anthropic says to measure your own workload.

My take: this is the right direction for agents that touch many files, endpoints or records. Treat it as an experiment with a before and after token count, not a default.

Have you tried code-driven tool calls in your agents yet, and where did they pay off?

#AIAgents #GitHubCopilot #Claude #DeveloperTools #SoftwareEngineering

Sources:
1. Programmatic tool calling in GitHub Copilot, GitHub Changelog, 2026-12-10. https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/
2. Programmatic tool calling, Claude Platform Docs. https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
3. Introducing advanced tool use on the Claude Developer Platform, Anthropic Engineering, 2025-11-24. https://www.anthropic.com/engineering/advanced-tool-use
4. Code Mode: the better way to use MCP, Cloudflare Blog, 2025-09-26. https://blog.cloudflare.com/code-mode/
