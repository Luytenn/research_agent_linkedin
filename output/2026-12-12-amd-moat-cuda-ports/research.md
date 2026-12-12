# Research: AMD MOAT, AI agents porting CUDA projects to ROCm/HIP

Date: 2026-12-12 (America/Lima). Category: Automation.

## Why this topic
Published Dec 11, 2026. No MOAT or CUDA-to-HIP migration post in memory/topics.md (the closest is the 2026-12-11 "Correct but Unsafe" CUDA kernel safety study, which is about kernel generation, not migration). It's a large, documented, agent-driven code migration with real upstream acceptance numbers, which carries over to Android migrations (Views to Compose, Kotlin/AGP upgrades).

## Facts (primary source: AMD ROCm Blogs, Jeff Daily, Dec 11, 2026; data as of Nov 30, 2026)
- MOAT = Migration Orchestration via Automated Translation; ports CUDA projects to HIP using Claude Code or Codex (models not named).
- 587 candidate repos screened, 179 adopted and forked into AMD-Ecosystem org.
- "127 ports built and passing their own test suites on AMD GPUs, 105 of them on both AMD wavefront widths and on Windows."
- "119 upstream pull requests opened, 38 merged or landed so far" (77 open, 4 closed), incl. Meta FAISS, NVIDIA barney and cuBQL.
- "about 111 million tokens across 137 projects" (validation ~48M, porting ~32M, review ~12M, planning ~7M); median complete port ~710K tokens; min ~67K (tsne-cuda), max ~3.7M (opencv_contrib); totals are lower bounds.
- 6,257 build commands, 1,992 failed ("about 16 failed builds for every complete port"); 6,411 test commands, 1,760 errored.
- At least 70 latent bugs across 40 ported projects; 45 issues against ROCm/AMD libraries; 8 LLVM compiler bugs.
- Five roles: intake, planner, porter, reviewer, validator. Validator records results against the exact commit.
- Validation on wave64 (Instinct MI200/MI300/MI350), wave32 (Radeon RX 7000/9000), Windows with AMD GPU.
- Humans: adoption, license exceptions, set-aside/gate waivers, "A person approves every pull request before it reaches a maintainer.", every maintainer reply.
- "MOAT sends at most one pull request per project." Opt-out via comment or opt-out issue.
- "A compile is not evidence." "Validation is where most of the interesting work happens."
- Lessons skill moat-cuda-to-rocm: 330+ entries, 93 runtime fault patterns; loadable into your own coding agent.
- Warp size 64 on GCN and CDNA 1-4, 32 on RDNA and CDNA 5; passing on one width doesn't guarantee the other.
- Post drafted with an AI coding agent from MOAT records, then reviewed and edited by the author.
- Examples: COLMAP (GPU SIFT landed after several review rounds), ALIEN (AMD build in nightly Windows installer), k2 (ROCm wheels, CI job), IBM aihwkit (points to AMD fork).

## Secondary coverage
- Phoronix (Michael Larabel, Dec 11): repeats numbers, MIT license on GitHub AMD-Ecosystem/moat, also lists PyTorch3D and TornadoVM HIP backend. No independent verification.
- AI.info (Dec 11): summary, notes single-source vendor claims.

## Opinions / interpretation (ours, labelled as such in the post)
- The merge rate (38/119) is the constraint: generation is cheap, maintainer review isn't.
- The setup (test gate on target hardware, human-approved PRs, one PR per repo, lessons file) is a template for any agent-driven migration.

## Not used
- AI.info's photo/image notes; HN thread (one comment, no content).
