Your AGENTS.md reads like policy. To a coding agent, it works more like a suggestion.

A paper posted on arXiv on December 8 by researchers from the University of Alberta, Microsoft and GitHub tested how well coding agents follow process rules: the "reproduce the bug first", "don't touch the tests", "run the checks before you finish" kind of instruction we all put in context files.

The setup: 771 rules mined from 51 instruction sources (skills, harness system prompts, project .md files, user instructions). Four models (GPT-5.6-Luna plus Flash-tier models from Qwen, GLM and DeepSeek) ran in mini-SWE-agent on 100 SWE-bench Pro tasks, scored on 14 mandatory rules. A Gemini-3.5-Flash judge graded each trajectory, and agreed with a human author about 90% of the time on a hand-checked sample.

What they found:
• Average adherence was 38.4% to 52.5%.
• Delete a rule from the prompt and agents still "follow" it 28.2% to 42.4% of the time. Part of what looks like obedience is the agent's own habit.
• Flip a rule and habits win. When "don't" rules were rewritten as "do", GPT-5.6-Luna's adherence fell from 100% to 40%.
• Passing and failing runs showed no significant difference in adherence. A green test suite says nothing about whether the agent followed your process.

Caveats matter: one harness, 100 tasks, 14 scored rules, smaller models, and an LLM judge. Frontier models in Claude Code or Codex may behave differently. But the direction matches what many of us see in review.

My takeaway for engineering teams:
1. Treat prose rules as guidance, not controls. If breaking a rule would hurt, enforce it in code: a hook, a CI check, a branch protection. The paper itself lists hooks over natural-language rules, and Claude Code's docs describe hooks as deterministic control that doesn't rely on the model choosing to act.
2. Check the trajectory, not only the diff. Did it reproduce the bug? Did it edit tests? Log it and audit it.
3. Test your rules. Remove one and see if behavior changes. If it doesn't, the rule costs tokens and buys nothing.

Which rule in your agent setup would you trust only if a machine enforced it?

#AIAgents #CodingAgents #SoftwareEngineering #DevTools #ClaudeCode

Sources:
1. Ling et al., "Coding Agents (Don't) Adhere to Process Requirements", arXiv 2612.12229, Dec 8, 2026: https://arxiv.org/abs/2612.12229
2. Full text (HTML), arXiv: https://arxiv.org/html/2612.12229v1
3. Claude Code docs, "Automate actions with hooks": https://code.claude.com/docs/en/hooks-guide
