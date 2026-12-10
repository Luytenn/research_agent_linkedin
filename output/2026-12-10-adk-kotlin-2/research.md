# Research: ADK for Kotlin 2.0, graph workflows (2026-12-10)

## Why this topic
Released 2026-12-09 (Google Developers Blog). Not covered in memory/topics.md in the last 30 days. The closest earlier topic (2026-12-09, Spring AI Agent 0.8.0 and the Koog feature freeze) is a different framework. Fits Kotlin + AI agents scope.

## Facts (primary sources)
- ADK for Kotlin 2.0, Dec 9, 2026, Guillaume Laforge: graph-based workflows on an idiomatic Kotlin DSL, "the same graph-based workflow orchestration as ADK Python"; gives "deterministic control over how agents, tools, and business logic work together." [S1]
- Everything is a Node: LlmAgent, Kotlin functions, tools (BaseTool.asNode), nested sub-workflows in one graph; node<In, Out> typed steps pass output directly to the next node, not through session state. [S1]
- Non-blocking on coroutines; nodes call emit(...) for progress. [S1]
- NodeConfig: per-node timeouts and exponential-backoff retries. requestInput(...) pauses for human review; graph resumes from checkpoint. [S1]
- ClassifierNode: Choice (multi-way) and Binary (thresholded probability); example LlmClassifier, threshold 0.7. [S1]
- OpenTelemetry spans invoke_workflow / invoke_node / generate_content over OTLP when OTEL_* vars are set. [S1]
- Spring Boot WebFlux sample: deterministic nodes look up the order and enforce the 30-day refund window; LLM handles language and extraction. [S1]
- Models: Gemini, Anthropic Claude, OpenAI / Chat Completions, Spring AI. 26 workflow samples each with a 1:1 Java interop counterpart; ADK for Java 2.0 planned. [S1]
- Android: ML Kit GenAI agentic APIs wrap ADK Kotlin for simple on-device agents; direct ADK for complex orchestration. [S1]
- Android setup page (updated 2026-12-09) still lists 0.1.0 artifacts (google-adk-kotlin-core-android:0.1.0), minSdk 24, JVM toolchain 17; warns not to embed API keys in apps. [S5]
- adk.dev graphs page: graph workflows at v2.0.0 for Python, TypeScript, Go, Kotlin; long prompt instructions become "less reliable"; "Some third-party integrations may not be compatible with graph-based workflows." [S2]
- Why we built ADK 2.0 (Jul 1, 2026): LLM-driven orchestration is "slow, expensive, and exhibit variance compared to a workflow or deterministic code." [S3]
- ADK for Kotlin 1.0 (Sep 9, 2026): multi-agent orchestration, KSP @Tool schemas, Room/AppSearch persistence, LiteRT-LM and ML Kit on-device. [S4, context only]

## Opinions / framing (mine)
- "Policy in a prompt is a suggestion"; use LLM where input is fuzzy, code where the rule is not.

## Not verified / not used
- Maven Central shows 2.0.0 but no exact date. GitHub release notes not reachable from this session (repo out of scope).
- Minimum Java/Kotlin versions and 1.x migration notes: not in sources, not used.
