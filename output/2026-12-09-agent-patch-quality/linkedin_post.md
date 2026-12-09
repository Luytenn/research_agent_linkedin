A green CI run says an AI agent's patch passes the tests you have. Two new papers show how much that leaves out.

The first, "Don't Over-Engineer It" (arXiv, Dec 2), looked at 6,790 agent-task pairs from 14 public agents on SWE-bench Verified. Agents often wrote far more code than needed: unrequested tests, docs, refactoring and error handling. Depending on the agent, the median patch ran from 0.67x to 8.20x the size of the human fix.

Size tracked with success. Patches at 1 to 1.5x the reference size resolved 59.6% of tasks; patches above 10x resolved 34.8%. The authors are clear this is observational, not proof that bigger patches cause failures.

The fix they tested is one short system-prompt rule: make the minimal change, and do not add tests, docs, type annotations, error handling or refactoring unless asked. Mean over-engineering fell 40% across 14 models from 7 providers, though only 14% once test files are excluded. Input tokens fell for 13 of the models. Resolution rates did not change significantly overall, so the win is smaller diffs to review and lower cost, not better fixes.

The second, "Green CI, Swallowed Errors" (arXiv, Dec 1), set a trap: a linter flags a bare except in a function whose docstring says the exception must propagate. Agents often "fixed" the warning by narrowing the handler to except ValueError and keeping the fallback. The warning disappears, CI goes green, and bad input still returns 0 instead of raising. Plain CI accepted 85.8% of these wrong repairs; adding ruff or pylint exception rules still let 50.0% through. On real library code, seven agents left the documented exception swallowed in 9.7% to 51.5% of traps.

What helped: one extra turn asking the agent to review each function against its docstring, and a CI test that checks the documented error path directly (it helped 4 of 5 agents tested).

What I would take into an agent workflow:
• Put a minimal-change rule in your agent instructions and review diff size, not just test status.
• When an agent clears a lint warning, check the error path it touched.
• Turn documented contracts ("raises X when...") into tests, so CI checks them.

Both have limits (single runs in the first, partly synthetic code in the second, simplified harnesses in both), so treat them as signals to test in your own repo.

Do you review agent patches by tests, by diff, or both?

#AIAgents #CodingAgents #CodeReview #SoftwareEngineering #ClaudeCode

Sources:
1. Desai, Wu, Sengamedu, "Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It", arXiv:2612.04613 (2026-12-02): https://arxiv.org/abs/2612.04613
2. Chen, Mo, He, "Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug", arXiv:2612.02421 (2026-12-01, v2 2026-12-04): https://arxiv.org/abs/2612.02421
3. Daily Eval, "A short prompt cut coding agent over-engineering" (2026-12-04): https://buttondown.com/dailyeval/archive/a-short-prompt-cut-coding-agent-over-engineering/
