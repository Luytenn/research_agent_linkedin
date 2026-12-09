# Research: Anthropic's 13-step playbook for taking an agent from idea to production

Date: 2026-12-09 (America/Lima)
Category: AI Agents

## Why this topic
Published Dec 7, 2026 and covered by The Decoder on Dec 8. Not covered in the last 30 days (memory/topics.md):
previous agent posts were about security incidents, protocols, tooling and benchmarks, not about the delivery
process for enterprise agents. Practical and evergreen for engineers.

## Facts (from the primary source, claude.com, Dec 7, 2026, author Abby Sticha with contributors)
- Playbook used by Anthropic's forward deployed engineers to take one agent from idea to production in large enterprises: 5 phases, 13 steps.
- Phases: 1 Prioritize; 2 Discover and design; 3 Build, evaluate, and prove it in production; 4 Go live; 5 Sustain.
- Steps: 01 Prioritize the use case; 02 Discover the use case; 03 Design the agent architecture; 04 Design the agent platform; 05 Design the acceptance criteria; 06 Build the agent prototype; 07 Create the evals; 08 Hillclimb on the evals; 09 Set up the prod environment; 10 Run in production shadow mode; 11 Finalize go-live sign-off; 12 Plan the rollout; 13 Maintain the agent.
- "an enterprise team can build a working agent prototype in days"; production "takes much longer, especially in regulated industries"; the time goes to system access, expert review and risk sign-off.
- Rule out simpler options first: existing Claude product, ML model for prediction, OR solver for optimization, plain code for deterministic workflows, single API call for one-pass classification/summarization. Quote: "Where deterministic rules are enough, we recommend writing code." Common failure: "building an agent for work that turns out to be fully deterministic once someone writes the rules down."
- Four routes after checkpoints: Build, Delay, Redirect, Backlog (Redirect and Backlog only named in a figure).
- Readiness: "most of the schedule risk in a build sits in this list"; start access requests, environment provisioning and security/architecture reviews on day one.
- Acceptance criteria agreed in writing before the build, targets locked before production testing; go/no-go "close to mechanical".
- Evals: "The best starting point is a snapshot of every production system the agent reads." Synthetic data: advise against relying on it beyond first prototypes. Graders weighted by error cost.
- Hillclimb: fix the most common failure mode first; set a budget and stop rule.
- Shadow mode: live cases "without acting on its outputs"; "Get the agent into production shadow mode as early as possible."
- Sustain: named owner before go-live; "regression evals on every change, including model upgrades"; alerts on drift and cost per case; users told "overriding it is expected".
- MCP: usually one server per source system; tools built around the agent's tasks, not every API endpoint.

## Context (Anthropic Engineering, "Building effective agents", Dec 19, 2024, Erik S. and Barry Zhang)
- "we recommend finding the simplest solution possible, and only increasing complexity when needed."
- Workflows = predefined code paths; agents = LLMs dynamically direct their own processes and tool usage.
- "Agentic systems often trade latency and cost for better task performance."

## Secondary coverage (The Decoder, Dec 8, 2026, Matthias Bastian)
- Summarizes the five phases and the "check whether simple code will do" message; consistent with the primary source.

## Opinions vs facts
- Opinion (mine, labeled in post as "what stood out to me"): selection of five practices.
- Everything else in the post is attributed to Anthropic's article.

## Not used
- startuphub.ai coverage (fetch failed, could not verify).
