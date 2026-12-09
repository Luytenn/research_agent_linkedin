JetBrains just put Koog, its Kotlin agent framework, into feature freeze. The new home for its ideas is a Spring project.

On December 3, the Spring team released Spring AI Agent 0.8.0, an experimental framework for building AI agents in Java and Kotlin, built in collaboration with JetBrains. The same day, JetBrains said Koog will get no new features. Koog stays open source (Apache 2.0), existing apps keep working, and the one-year no-breaking-changes promise for stable modules holds.

The design is the interesting part. Agents are explicit, typed graphs: an Agent<I, O> takes and returns records or Kotlin data classes, and ModelGraphAgent mixes model calls, tool calls, deterministic checks and human-in-the-loop interrupts as nodes you can unit test one by one. GraphAgent orchestrates subagents, with parallel branches. A CheckpointFeature saves state after every node and tool round, so a long-running agent can resume after a crash or after waiting for human approval.

Streaming uses a plain Source<T> loop on virtual threads instead of Reactor chains, and Spring AI 3.0 (target: May 2027, when this project is planned to merge in) drops the mandatory Reactor dependency. The Spring team owns the Java core; JetBrains is building the Kotlin DSL and extensions, which are still in progress. Kotlin Flow support is planned, not shipped.

What it means if you build with Kotlin:
- Koog on Spring: nothing to do today. JetBrains suggests migrating after the stable release, with agent skills to help planned for Q1 2027. It is not a drop-in swap: the graph mental model carries over, the API does not.
- Koog on Android or KMP: there is no direct replacement. JetBrains points to a server-side Spring AI Agent reached over HTTP or MCP, Google's ADK for Kotlin on Android, or Llamatik for local models in shared code.
- New projects: 0.8.0 is incubating in spring-projects-experimental. Prototype with it, but don't bet a production roadmap on APIs that will move before 3.0.

The bigger signal: typed state, testable nodes, checkpoints and explicit human pauses are becoming the default for JVM agents, not a free-form loop around a model.

If you shipped Koog in a mobile or multiplatform app, which path are you taking?

#Kotlin #SpringBoot #AIAgents #Java #AndroidDev #JetBrains

Sources:
1. Spring Blog, Introducing Spring AI Agent (2026-12-03): https://spring.io/blog/2026/12/03/spring-ai-agent-announcement/
2. JetBrains, What Spring AI Agent Means for Koog Users (2026-12-03): https://blog.jetbrains.com/kotlin/2026/12/what-spring-ai-agent-means-for-koog-users/
3. JetBrains, Spring AI Agent for Java and Kotlin (2026-12-03): https://blog.jetbrains.com/kotlin/2026/12/spring-ai-agent-for-java-and-kotlin-the-next-step-in-the-jetbrains-spring-partnership/
4. Tproger (2026-12-04): https://tproger.ru/news/spring-i-jetbrains-vypustili-eksperimentalnyj-frejmvork-spring
