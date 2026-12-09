The most useful line in Anthropic's new agent playbook is an instruction not to build one: "Where deterministic rules are enough, we recommend writing code."

On December 7, Anthropic published "How Anthropic's engineers turn ideas into AI agents", the process its forward deployed engineers use to take one agent from idea to production inside large enterprises. It runs to five phases and 13 steps.

The starting claim is honest: a team can build a working prototype in days, but production takes much longer, especially in regulated industries. The delay is rarely the model. It is system access, expert review and risk sign-off.

Phase 1 is a filter. Before calling something agent-shaped, rule out an existing product, a classic ML model, an optimization solver, plain code, or a single API call. One failure they call out: an agent built for work that turns out to be fully deterministic once someone writes the rules down.

What stood out to me as an engineer:

- Start access requests and security reviews on day one. That list is where most of the schedule risk sits.
- Agree acceptance criteria in writing before the build, so go-live is close to a mechanical decision.
- Build evals from snapshots of real production data. Synthetic data is fine for first prototypes, not beyond.
- Run the agent in shadow mode on live cases as early as possible, without acting on its outputs.
- Name an owner before launch, and run regression evals on every change, including model upgrades.

It also echoes Anthropic's 2024 advice in "Building effective agents": find the simplest solution possible and add complexity only when needed.

Which step does your team skip most often: the "should this even be an agent" check, or the shadow mode run?

#AIAgents #Claude #SoftwareEngineering #LLMOps #MLOps

Sources:
1. Anthropic (Claude), "How Anthropic's engineers turn ideas into AI agents", Dec 7, 2026: https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents
2. The Decoder, "Anthropic tells companies to check whether simple code will do before building an AI agent", Dec 8, 2026: https://the-decoder.com/anthropic-tells-companies-to-check-whether-simple-code-will-do-before-building-an-ai-agent/
3. Anthropic Engineering, "Building effective agents", Dec 19, 2024: https://www.anthropic.com/research/building-effective-agents
