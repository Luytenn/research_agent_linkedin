# Topics covered

| Date | Topic | Category | Status |
|------|-------|----------|--------|
| 2026-12-10 | Play DEX code optimization threshold (25% optimization/obfuscation/shrinking, apps >10 MB DEX, Feb 15 2027): library consumer keep rules (package-wide -keep) cap R8; codegen, entry-point-only, conditional rules, no keepnames; android analyze matches vitals; Jetpack Keep annotations alpha | Android | draft |
| 2026-12-10 | Proton Lumo Code (Dec 10): what coding-agent privacy features protect; device encryption still decrypted on the inference server, client-side placeholder redaction, project-folder boundary, signed session log (lumo verify), Hunting opens draft GitLab MRs only | AI Agents | draft |
| 2026-12-10 | Claude Tag GA in Slack (Dec 8): channel connector credentials are shared by every member; first credential applies to all of Slack, anyone can tag by default, public-channel access reaches joiners, workspace notes cross channels; dedicated service identities, single-channel bundles | Claude | draft |
| 2026-12-10 | Coding agents asked to harden TLS dropped post-quantum key exchange (OX via CSO, Dec 10): 17/56 hardening runs, 12/20 audit write-outs, 43/64 classical-only new crypto vs 18/20 PQ with a confidentiality requirement; runtime defaults hide it from the diff; ALB CLI/IaC default 2016-08 | AI Agents | draft |
| 2026-12-10 | Gemini agent team minis (Dec 9): own Workspace account, verified identity, name@agents address, zero default access, human owner, approval checkpoints, Model Armor; open question who can email them; onboard like a service account, shares are grants | AI Agents | draft |
| 2026-12-10 | Claude Usage Policy bans cryptanalysis research (Dec 8): no novel methods to break widely used crypto (incl. PQ replacements, protocol design), live on Opus 5.5/Fable 5.2/Mythos 5.2, <0.006% of Opus sessions; carve-outs for adding encryption, crypto bug fixes, cipher suites; false positives via /feedback | Claude | draft |
| 2026-12-10 | How fast can you stop a compromised AI agent: RSA ID IQ Report (2,551 leaders; ~80% need >1 hour or can't; 70% vs 22% incidents by revocation speed; 33% owner coverage), vendor-survey caveats, RFC 8693 revocation not propagated to exchanged tokens; revocation drill | AI Agents | draft |
| 2026-12-10 | Audit agent harness code when the model changes: Claude Code /claude-api harness-audit (2.1.335) flags loop limits, subagents, context management; Anthropic dropped resets/sprints, narrowed evaluator; one component per eval run; hidden tunings (Arize cap 15) | Claude | draft |
| 2026-12-10 | ADK for Kotlin 2.0 (Dec 9): graph workflows on a Kotlin DSL, typed nodes, NodeConfig timeouts/retries, requestInput checkpoints, OTel spans; policy in code (30-day refund sample); Android via ML Kit GenAI agentic APIs, setup page still 0.1.0 | Kotlin/Compose | draft |
| 2026-12-10 | Workload authorization grants for Claude Managed Agents (beta Dec 8, self-hosted Dec 9): per-agent OAuth tokens for MCP servers via 45-second JWT grant (RFC 7523, IETF draft), no stored secret; check issuer plus subject, revoked tokens live until expiry | Claude | draft |
| 2026-12-10 | Android Studio Rabbit 3 Views to Compose migration on your chosen agent: plan approval, screenshot parity + visual audit report, optional feature flag; Views in maintenance mode; review state hoisting | Kotlin/Compose | draft |
| 2026-12-10 | Claude async tools GA on Messages API (beta in Managed Agents): running tool_result + wait_20261101, API keeps no timeout or call tracking, app owns job state, failed results, approvals in own code | Claude | draft |
| 2026-12-10 | Claude Platform Terraform provider beta (anthropics/anthropic): agents, environments, vaults, skills, workspaces as code; prompts/memory in plaintext state, write-only secrets, deletion protection, lock file | Claude | draft |
| 2026-12-09 | Amazon Ergo open-weights coding model (1.1T MoE, 55B active, $1/$3 per M on Bedrock, $1.41/task): model card says trails closed models on first attempt, let the agent verify its changes | AI Agents | draft |
| 2026-12-09 | Kong Konnect MCP CVE-2026-13341: User-Agent stored in analytics becomes an indirect prompt injection, credential exfiltrated via markdown image; fixed 1.0.0 (neutralize fields, raw plugin config off), repo archived | AI Agents | draft |
| 2026-12-09 | REVIEW.md for Claude Code reviews: review-only rules read from the protected base branch, never the PR; local /code-review support (2.1.333/2.1.334), cloud fix 2.1.341 | Claude | draft |
| 2026-12-09 | Claude finds a dwarf planet candidate in public telescope data (shift-and-stack, up to 25,000 paths per patch, under five hours); verification via planted fakes, repeat detections, MIT TESS confirmation | Claude | draft |
| 2026-12-09 | Coding agent patch quality: over-engineering (median 0.67x-8.20x reference, minimal-change prompt -40%) and swallowed documented errors that green CI accepts (85.8%) | AI Agents | draft |
| 2026-12-09 | How Uber evaluates agent skills: blind with/without ablations (87% win, 6x tool errors without), trajectory grading, per-skill cost, 70-90% pass-rate evals | AI Agents | draft |
| 2026-12-09 | Anthropic 13-step agent playbook: check whether plain code will do, day-one access/security reviews, production-data evals, shadow mode, named owner and regression evals on model upgrades | AI Agents | draft |
| 2026-12-09 | GitHub requires expiring user tokens for new GitHub Apps/OAuth apps from Jan 5, 2027: 8-hour ghu_, 6-month single-use ghr_ refresh, opt-out removed; React2Keys token theft as context | Automation | draft |
| 2026-12-09 | Anthropic randomized trial of Claude Code in social science: 46% vs 27% adoption, 14% more projects, finished papers +3.5% (CI crosses zero); bottlenecks are data and writing | Claude | draft |
| 2026-12-09 | Hugging Face harness adapters: per-harness LoRAs trained with GRPO inside the agent loop; Pi 56.2%->70.8% Terminal-Bench 2.1, fewer tokens/tool calls; effort does not transfer | AI Agents | draft |
| 2026-12-09 | Interoperable Context working group (OpenAI, Microsoft, NVIDIA, Notion): portable agent context via MCP, AGENTS.md, Agent Skills, Agent Plugins; memories stay private | AI Agents | draft |
| 2026-12-09 | ClickFix campaign tasks the legitimate OpenCode agent (allow-all config, auto-approve, per-device prompts) to collect cookies; fake PDF Viewer extension; hourly persistence | AI Agents | draft |
| 2026-12-09 | Spring AI Agent 0.8.0 (Spring + JetBrains) and the Koog feature freeze: typed agent graphs, checkpoints, migration paths for Spring, Android and KMP | Kotlin/Compose | draft |
| 2026-12-09 | Pacing the frontier: OpenAI's loss-based common limits vs Anthropic's case for multi-metric pacing (RL gains, gaming, embedded evaluators) | AI | draft |
| 2026-12-09 | Microsoft governance for local coding agents: Entra Agent ID for Claude Code/Copilot CLI, Intune discovery, MXC containment, Defender runtime protection, MCP firewall limits | AI Agents | draft |
| 2026-12-09 | GitHub Actions blocks pull_request_target by default in public repos (Dec 2): event policies, Policy insights, AI review bots and fork secrets | Automation | draft |
| 2026-12-09 | Vulkan as Android's graphics standard: OpenGL ES feature-frozen, ANGLE as GL driver roadmap, Dragon Quest Walk 59%->4% missed frames, VkQuality gating | Android | draft |
| 2026-12-09 | Google Agent Anomaly Detection Token Misuse detector: token spikes, recursive meta-summaries, loops; two-stage screening, recall 29%->76% | AI Agents | draft |
| 2026-12-09 | AI-discovered crypto weaknesses (Anthropic/OpenAI joint statement); Chrome/Edge distrust P-256 CA keys March 15, 2027; NIST accelerates PQC | AI | draft |
| 2026-12-09 | Google A2UI 1.0: stable generative UI protocol, bidirectional function calls, allowedCallers permissions, Compose renderer still 0.9.1 | AI Agents | draft |
| 2026-12-08 | Google Play adaptive quality: Tier 3 + foldable screenshots April 2027, target API 37 August 2027 | Android | draft |
| 2026-12-08 | Android 17 QPR2 in AOSP: app memory budgets, REASON_MEMORY_LIMITER, self-broadcasts no longer keep apps alive | Android | draft |
| 2026-12-08 | Porter + ProfilingManager: field heap dumps and traces cut user-perceived ANRs 56% (leaks, WorkManager loop, GIF jank) | Android | draft |
| 2026-12-08 | FBI PSA on AI-agent-driven attacks (ARTEX): automate containment, short-lived tokens, human sign-off for agents reading untrusted input | AI Agents | draft |
| 2026-12-08 | GitHub Copilot Fusion: multi-model orchestration tops the Coding Agent Index (single/cascade/critique) | AI Agents | draft |
| 2026-12-08 | Claude Code 2.1.339/2.1.340: mv asks in accept edits, MCP browser actions checked, auto mode safety check moves server-side | Claude | published (Facebook) |
| 2026-12-08 | Kotlin 2.5.0: return-value checker default, JDK 17 compiler, AGP 8.8.2, Wasm Stable | Kotlin/Compose | draft |
| 2026-12-08 | Indirect prompt injection campaign targeting AI coding agents (531 domains, git exfiltration) | AI Agents | draft |
| 2026-12-08 | Jetpack Compose November '26 release (1.13): FlexBox stable, ConstraintLayout deprecated | Kotlin/Compose | draft |
| 2026-12-08 | Android 18 beta 1: behavior changes to check now, plus developer verification 2027 | Android | draft |
