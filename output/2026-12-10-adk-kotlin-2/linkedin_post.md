If your agent's refund policy lives in a prompt, it is a suggestion. ADK for Kotlin 2.0 lets you move it into code.

Google released ADK for Kotlin 2.0 on December 9. The headline feature is graph-based workflows built on a Kotlin DSL, the same orchestration model ADK Python already has. The post's own framing: "deterministic control over how agents, tools, and business logic work together."

The model is simple. Everything is a Node: an LlmAgent, a plain suspending function, a tool, or a whole sub-workflow. Typed node<In, Out> builders pass output straight to the next node instead of through session state. Execution runs on coroutines and Flow, and a node can emit progress as it goes.

The production pieces are what I would look at first:
- Per-node timeouts and exponential-backoff retries via NodeConfig.
- requestInput() pauses a node until a person answers, then resumes from a checkpoint.
- ClassifierNode for LLM-based routing, with a probability threshold for binary decisions.
- OpenTelemetry spans per workflow, node and model call, exported over OTLP.

The Spring Boot sample shows the idea best: deterministic nodes enforce a 30-day refund window, and the LLM handles language and extraction. Google's ADK team argued the same in July, calling LLM-driven orchestration "slow, expensive" and variable compared to a workflow or deterministic code.

For Android developers, the release says ML Kit GenAI agentic APIs wrap ADK Kotlin for simpler on-device agents, with direct ADK access for complex orchestration. One caution: the Android setup page still shows 0.1.0 artifacts, so check coordinates before you copy them. Models include Gemini, Claude, OpenAI Chat Completions and Spring AI, and every one of the 26 workflow samples has a Java interop counterpart.

My takeaway: use the LLM where the input is fuzzy, and code where the rule is not. A graph makes that boundary visible and testable.

Where does your team draw that line today: in the prompt, or in code?

#Kotlin #AIAgents #AndroidDev #ADK #SoftwareEngineering

Sources:
1. Announcing ADK for Kotlin 2.0 (Google Developers Blog, Dec 9, 2026): https://developers.googleblog.com/en/announcing-adk-for-kotlin-20-graph-based-workflows-and-production-ready-agents-for-the-jvm/
2. Graph-based agent workflows (ADK docs): https://adk.dev/graphs/
3. Why we built ADK 2.0 (Google Developers Blog, Jul 1, 2026): https://developers.googleblog.com/en/why-we-built-adk-20/
4. Build ADK agents for Android (Android Developers, updated Dec 9, 2026): https://developer.android.com/ai/adk
