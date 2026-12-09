# Research: Spring AI Agent 0.8.0 and the Koog feature freeze (2026-12-09)

## Why this topic
Not covered in memory/topics.md in the last 30 days (closest: A2UI 1.0, Kotlin 2.5.0, Copilot Fusion). Announced 2026-12-03; it directly affects Kotlin teams that adopted Koog, including Android/KMP users. ML Kit Decisions and Studio Stingray were excluded because earlier runs drafted them (on side branches, not yet on main).

## Facts (from sources)
- Spring AI Agent: new Spring project, "type-safe agentic foundations" for Java and Kotlin, modules built on Spring AI 2.1; 0.8.0 "just released"; incubating in spring-projects-experimental/spring-ai-agent; planned merge into Spring AI 3.0, May 2027. [1][4]
- Core types: Agent<I, O> (sync result/resumeResult, async run/resumeRun); ChatClientAgent; ModelGraphAgent (nodes/edges mixing model/tool calls, deterministic checks, human-in-the-loop interrupts, subgraphs); GraphAgent (subagents, AgentNodes.parallel with SelectionPolicy); DELEGATED/FORKED context. [1]
- Durability: SessionFeature, CheckpointFeature (checkpoint after every node and tool round; resume after crash or human input; in-memory and file stores). A2A client and server. [1][4]
- Streaming: Source<T> on virtual threads (platform thread fallback); Reactive Streams adapters; Kotlin Flow planned. [1][3][4]
- Spring AI 3.0 drops mandatory Reactor dependency, supports Java 17 and 21, Java 25+ recommended. [1]
- Roles: Spring team maintains core; JetBrains builds Kotlin extensions and DSL (still in development). [3][4][2]
- Koog: introduced May 2025; no new features; stays Apache 2.0; existing apps keep working; May 2026 promise of at least one year without breaking changes in stable modules holds; migrate after stable release (May 2027); agent skills to help planned Q1 2027; not a drop-in swap, API/config differ, not every Koog feature will be supported. [2][4]
- Non-Spring: Ktor users pointed to LangChain4j, LangGraph4j, Google ADK. KMP/Android: no direct replacement; server-side Spring AI Agent via HTTP or MCP, ADK for Kotlin on Android, Llamatik (llama.cpp) for local models in shared KMP code. [2][4]
- Koog page still lists JVM, JS, WasmJS, Android, iOS targets. [5]

## Opinions (labelled as such in the post)
- The "bigger signal" paragraph (typed state, testable nodes, checkpoints becoming the default) is the author's interpretation.
- "Don't bet a production roadmap on 0.8.0" is the author's advice, grounded in the experimental/incubating status.

## Not used
- Feature list from Tproger "present or planned" (multimodality, caching, MCP, OpenTelemetry): status of each item unclear, omitted.
- JetBrains workforce reduction reports: unrelated, unverified link to this decision.
