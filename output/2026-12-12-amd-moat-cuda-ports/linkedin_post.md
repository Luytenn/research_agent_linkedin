AMD let AI agents port 127 CUDA projects to its GPUs. Maintainers have merged 38 of them.

AMD's ROCm team published the numbers behind MOAT (Migration Orchestration via Automated Translation) on December 11. It uses Claude Code or Codex to port CUDA projects to HIP. By November 30 they had screened 587 repositories and adopted 179. They completed 127 ports that pass the projects' own test suites on AMD GPUs, and 105 of those also pass on both AMD wavefront widths and on Windows. They opened 119 upstream PRs, and 38 are merged or landed so far.

The setup is more useful than the headline count.

Five agent roles, each with one job: intake, planner, porter, reviewer, validator. The validator runs the project's tests and records results against the exact commit. In AMD's words: "A compile is not evidence."

People make the decisions that leave the sandbox. An agent can't adopt a project. "A person approves every pull request before it reaches a maintainer." MOAT sends at most one PR per project, and a maintainer can stop it with a comment or an opt-out issue.

Failure is normal and it gets measured. The agents ran 6,257 build commands and 1,992 failed, about 16 failed builds for every finished port. They used about 111 million tokens, and the median complete port took about 710,000.

What the agents learn goes into a skill you can reuse. The most common trap was warp size. CUDA code often assumes 32 lanes, but AMD's Instinct (CDNA 1 to 4) GPUs run 64. So passing on wave32 doesn't prove anything on wave64. The lessons skill now has 330+ entries, 93 of them runtime fault patterns, and you can load it into your own coding agent.

Side effects: at least 70 latent bugs found in the original projects and 8 LLVM compiler bugs.

Caveat: every figure comes from AMD's own post, not independent verification.

Takeaways for any large agent-driven migration (Views to Compose, a Kotlin upgrade, a build-system move):
- Make the project's own tests on the target hardware the gate, not "it builds."
- Let agents prepare the change and have a person approve every PR. Keep it to one PR per repo, with an easy opt-out.
- Write each failure into a lessons file so the next port starts out ahead.

The 38 out of 119 is the number to watch. Producing code got cheap, and maintainer review didn't. Is your team tracking accepted changes, or just generated ones?

#AIAgents #SoftwareEngineering #GPU #OpenSource #ClaudeCode #DevTools

Sources:
1. AMD ROCm Blogs, "MOAT: Porting 100+ CUDA Projects to ROCm with AI Agents" (Dec 11, 2026): https://rocm.blogs.amd.com/software-tools-optimization/moat-agent-ports/README.html
2. Phoronix, "AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP" (Dec 11, 2026): https://www.phoronix.com/news/AMD-MOAT-AI-Porting-CUDA-Code
3. AI.info, "AMD says AI agents ported 127 CUDA projects to HIP" (Dec 11, 2026): https://ai.info/news/amd-moat-ai-agents-cuda-hip-ports
