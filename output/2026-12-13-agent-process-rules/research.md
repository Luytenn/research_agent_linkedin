# Research: Coding agents follow process rules about half the time (arXiv 2612.12229)

Date: 2026-12-13 (America/Lima)
Category: AI Agents

## Why this topic
Not covered in the last 30 days (memory/topics.md has no entry on process-rule adherence). Closest past topics: Superpowers benchmark (Dec 13, process plugin cost/accuracy) and IntentBench (Dec 11, silent overrides of user terms); this paper measures whether agents follow the rules in context files, skills and system prompts, a different question with direct advice for teams writing AGENTS.md/CLAUDE.md.

## Facts (from the primary source)
- Paper: "Coding Agents (Don't) Adhere to Process Requirements", Ling, Lin, Patel, Davies, Payne, Hiciano, Garriga, Yang. arXiv 2612.12229 v1, submitted 2026-12-08. Affiliations: University of Alberta, Microsoft, GitHub, Amii, Stony Brook University.
- 771 process requirements extracted from 51 instruction sources: SWE-bench Pro user instruction, OpenCode /review command, 15 Superpowers skills (346 rules), mini-SWE-agent and OpenCode system prompts, 11 CTXbench .md files, 18 OpenCode .md files.
- 11 topics (code conventions, tool use, lifecycle, testing, no shortcuts, communication, change scope, delegation, failure recovery, file scope, security); 88.3% mandatory.
- Models: GPT-5.6-Luna, Qwen-3.8-Flash, GLM-5.3-Flash, DeepSeek-V4.1-Flash; harness mini-SWE-agent; 100 SWE-bench Pro tasks; 14 mandatory rules scored.
- Judge: Gemini-3.5-Flash, 1 = adheres or not triggered, 0 = violation; agreement with author labels 90% (110 trajectories, Appendix E.2); jury did not improve agreement.
- Global adherence (original rules): GPT 52.5, GLM 46.4, Qwen 41.7, DeepSeek 38.4.
- Deletion (local adherence before -> after): GPT 72.2 -> 34.0, GLM 51.8 -> 29.1, Qwen 47.2 -> 42.4, DeepSeek 45.8 -> 28.2. Abstract: "still adhere to it at 28.2%-42.4%, far higher than zero".
- Reversal Don't -> Do: GPT 100 -> 40, GLM 70.0 -> 44.0, Qwen 86.0 -> 43.0, DeepSeek 52.6 -> 45.4. Do -> Don't: GPT 100 -> 92.0, GLM 94.9 -> 41.4.
- Passing vs failing trajectories: no significant adherence difference (bootstrap with Bonferroni, Mann-Whitney U). Conclusion: "high Functional Correctness does not indicate high rule adherence".
- Recommendations (Appendix F headings): formalize rules for precise execution; "Enforce required actions with hooks rather than natural language rules"; abstract: train agents to follow process requirements and correct violations at runtime.
- Limitations stated: one harness, 100 tasks, 16 rules (14 scored), no second annotator, pipeline built and evaluated on same annotated sources.

## Supporting source
- Claude Code docs, hooks guide: hooks "give you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them. Use hooks to enforce project rules".

## Opinion / commentary (kept separate)
- MindPattern (Dec 9, "Your agent harness is billing you for rules the model ignores"): numbers match the paper; argues prose rules are a weak control and process rules belong in hooks or trace checks. Its claim that the paper never mentions hooks is contradicted by the paper's Appendix F heading; not used.
- My own interpretation in the post: part of apparent obedience is default habit (deletion result); test rules by removal. Labelled as takeaways.

## Dropped
- Per-rule adherence ranking (paper does not give one).
- Claims about frontier models in Claude Code/Codex (not tested; stated as caveat).
