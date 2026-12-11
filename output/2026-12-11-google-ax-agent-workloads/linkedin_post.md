The sandbox that runs your coding agent should never see the real API key.

That is the design choice I find most useful in AX (Agent Executor), the open source control plane for AI agent workloads that Google described on December 10. It is a developer preview (v0.4.0, v1alpha1 APIs), built on Agent Substrate.

You declare an agent run in three YAML files:
- Workspace: task image, CPU and memory limits, seed files and setup commands. Each task gets its own copy.
- Gateway: the hosts the sandbox may reach. Requests to any other host fail.
- Task: the goal, the agent command, then the unit tests, which run after the agent exits. The tests decide the outcome, not the agent's own summary.

The credential handling is the part worth copying. The key lives in a Kubernetes Secret, the sandbox only holds a placeholder, and the Gateway's egress proxy adds the real key to approved outbound requests. In my reading, a prompt-injected agent cannot leak a key it never had. It can still spend that key's quota through approved hosts, which is why the post recommends a dedicated key.

The same files run on a local kind cluster and are promoted to GKE with ax promote. In Google's example the GKE run finished 13 seconds after promotion with the same result.

Read the caveats before you plan around it:
- Approval policies and token or timeout budgets are on the AX roadmap, not shipped yet.
- ax describe does not currently show requests the Gateway refuses, so a stalled task means reading the agent log.
- debug: true enables ax ssh into the sandbox. Local development only.
- Promote does not copy Secrets, and package registries need their own Gateway rules.
- The README warns of major breaking changes before a stable release.

Even if you never run AX, the pattern transfers to any agent setup: a per-task workspace, a default-deny egress list, credentials injected outside the sandbox, and a test command that decides success.

Where does your agent's API key live today: inside the sandbox, or outside it?

#AIAgents #Kubernetes #GKE #AgentSecurity #DevOps

Sources:
1. Declare AI agent workloads once and run them from your laptop to Kubernetes with AX, Google for Developers Blog (Dec 10, 2026): https://developers.googleblog.com/run-ai-agents-on-kubernetes-with-ax/
2. Agent Substrate on GKE overview, Google Cloud docs (updated Dec 10, 2026): https://docs.cloud.google.com/kubernetes-engine/ai-ml/install-overview-substrate
3. google/ax repository and roadmap, GitHub: https://github.com/google/ax and https://github.com/google/ax/blob/main/docs/roadmap.md
