# Research: Google AX (Agent Executor) for agent workloads, Dec 10, 2026

## Why this topic
Not covered in memory/topics.md in the last 30 days (no AX, Agent Substrate or agent-on-Kubernetes post). New Google release on Dec 10, 2026, directly relevant to AI agents and engineering automation. Angle: credentials injected outside the sandbox and tests deciding success, plus preview caveats.

## Facts (sourced)
- Google for Developers Blog, Dec 10, 2026 (Ivan Nardini, Drake Williams): AX is "an open source control plane for AI agent workloads built on Agent Substrate". AX v0.4 developer preview, pinned at v0.4.0, v1alpha1 APIs still evolving.
- Three manifests: Workspace (image, 2 CPU / 4Gi in the example, seed files, setup commands; each task gets its own copy), Gateway (allowed hosts; example allows only generativelanguage.googleapis.com; "Requests to any other host fail"), Task (goal, env, debug flag, commands; agent runs, then unit tests; "the tests, not the agent, decide the result").
- Credentials: key in a Kubernetes Secret labeled ax.io/credential=true; the sandbox holds only a placeholder; the Gateway replaces it with the real key on approved requests. Requests still spend the key's quota; a dedicated key recommended.
- Local kind cluster, then `ax promote task fix-test --to <context>` to GKE. GKE 1.37.3, two c3-standard-4 nodes, finished 13 seconds after promotion with the same result. Promote does not copy Secrets; WorkerPool sizing and Agent Substrate install needed.
- Caveats: `ax describe` does not currently show requests the Gateway refuses; `debug: true` enables `ax ssh`, local development only; package registries need explicit Gateway rules; multi-turn tasks not yet supported (issue #649); budgets on roadmap.
- AX roadmap (GitHub): Stabilize Core Specs includes "token/timeout budgets" and "approval policies" for Task; later SPIFFE identities, budget guardrails, telemetry.
- AX README (GitHub): Apache 2.0; "will likely introduce major breaking changes prior to a stable release".
- Agent Substrate on GKE docs (updated 2026-12-10): open source, GKE Standard only, 1.37+, Dataplane V2, c3-standard-4+ workers, gVisor runtime by default, optional microVM runtime, mTLS between components, SPIFFE allowlist at ingress, no extra charge beyond GKE resources.

## Opinions (author)
- A prompt-injected agent cannot leak a key that never enters its sandbox (inference from the placeholder design).
- The pattern (per-task workspace, default-deny egress, injected credentials, test-decided success) transfers to any agent setup.

## Not used
- README and roadmap fetched copies were cached (Oct 29 / Sep 24, 2026); used only for license, breaking-change warning and roadmap items that the Dec 10 blog also points to.
