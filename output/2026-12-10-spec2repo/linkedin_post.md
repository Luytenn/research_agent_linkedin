In a new benchmark, the best coding agent setup passed 73.2% of the capabilities it was asked to build. The best result for finishing a whole repository was 8.7%.

The benchmark is Spec2Repo (listed on arXiv as SpecBench), posted December 8. Each of its 150 tasks gives an agent a natural-language behavioral specification and an empty workspace, in Python, TypeScript, Rust, Java or Go. Design is left to the agent. 16,597 hidden tests check only the declared public interface, grouped into 1,962 capabilities. A capability counts only if all of its tests pass.

Six frontier models ran under two scaffolds each: a bash-only agent and a production CLI agent. The top configuration was Claude Opus 5 on mini-swe-agent at 73.2%. The best resolve rate was 13 of 150 tasks, and 118 tasks were resolved by no configuration at all.

The failure analysis is the useful part:
- About half of the lost capabilities miss exactly one behavior.
- Failures cluster at hand-offs between components. In 71.5% of sampled integration failures, each step tested on its own passed.
- Most misses are code that exists but is wrong, not code that is missing.

And the finding I would pin above every agent workflow: in 79.2% of runs, the agent's last self-test before submitting passed. Those runs delivered about the same as the average run (a mean of 60% vs 59% of capabilities delivered). The agents wrote tests from the same reading of the spec as their code, so the tests agreed with the implementation, and rarely combined two capabilities.

This matches what Anthropic reported in March about long-running harnesses: agents "reliably skew positive when grading their own work", and separating the agent doing the work from the agent judging it was "a strong lever".

What I take from it for engineering teams:
1. A green self-written test suite is not evidence the spec is met. Derive acceptance tests from the spec independently, by a person or a separate agent that never saw the implementation.
2. Put cross-component tests first. Unit tests passed here while the hand-offs broke.
3. Review against the spec, not the diff. The usual bug is a wrong edge case in code that looks complete.

How does your team keep an agent from grading its own homework?

#AIAgents #SoftwareEngineering #Testing #CodingAgents #ClaudeCode

Sources:
1. SpecBench: Evaluating Coding Agents on Specification-Driven Repository Generation (arXiv 2612.13254, 2026-12-08): https://arxiv.org/abs/2612.13254
2. Spec2Repo project page (results and failure analysis): https://openenvision.org/Spec2Repo/
3. Hugging Face Papers listing, Spec2Repo (December 2026): https://huggingface.co/papers/2612.13254
4. Anthropic Engineering, Harness design for long-running application development (2026-03-24): https://www.anthropic.com/engineering/harness-design-long-running-apps
