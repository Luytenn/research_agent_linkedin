# Sources

1. Programmatic tool calling in GitHub Copilot. GitHub Changelog. Published 2026-12-10.
   https://github.blog/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/
   Findings: public preview, opt-in, run_program JavaScript, permissions/hooks/sandbox still apply, version floors.
2. Programmatic tool calling. Claude Platform Docs (Anthropic). Living doc, status stable, read 2026-12-11.
   https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
   Findings: allowed_callers, token numbers (38%, 20-40%, +8% on τ²-bench), fit guidance, security notes.
3. Programmatic tool calling. OpenAI API Docs. Living doc, no date shown, read 2026-12-11.
   https://developers.openai.com/api/docs/guides/programmatic-tool-calling
   Findings: JavaScript in isolated V8, per-call argument checks, direct calling for writes and approvals.
