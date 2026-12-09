# Research: Google A2UI 1.0 (stable generative UI protocol for agents)

Date: 2026-12-09 (America/Lima). Category: AI Agents.

## Why this topic
Not covered in the last 30 days (memory/topics.md). InfoQ covered the release on 2026-12-07, and it links AI agents with Android UI (the Jetpack Compose renderer lags at 0.9.1). Other unmerged runs today covered ML Kit Decisions and Android Studio Stingray, so this avoids both.

## Facts (with source)
- A2UI 1.0 is "the first stable version of our open protocol for generative UI"; agents reply with interactive screens, apps render with their own native components [1].
- Functions are catalog-defined abstractions that avoid sending raw executable code; agents must conform to the renderer's catalog [3].
- 1.0 adds bidirectional function calls ("a flight or reservation picker can check availability on the spot") [1]; callFunction replaced by callRendererFunction, plus new callAgentFunction answered with agentFunctionResponse [2]. 0.9 was one-way agent to renderer [4].
- allowedCallers enum rendererOnly / agentOnly / rendererOrAgent, default rendererOnly; violations or unregistered functions rejected with INVALID_FUNCTION_CALL [2][3].
- requiresUserActivation (default false) restricts a function to rendererOnly; basic catalog openUrl sets it true [2][3].
- Breaking changes: client/server renamed renderer/agent; @ prefix for protocol keys (@path, @call, @accessibility, @checks, @metadata, @catalogId); updateDataModel value required, null deletes; MIME type application/a2ui+json (was application/json+a2ui); catalogs without protocolVersion default to "0.9" [2].
- Also new: multi-catalog mixing on one surface, theme/primaryColor removed, @index for templates [2].
- Renderers: React, Angular, Lit, Flutter, SwiftUI; Jetpack Compose "currently v0.9.1, and v1.0 coming soon" [1][4].
- Agent SDKs: Python, TypeScript, Dart [1].
- Adopters named: Atlassian (Jira work items), Alation, Bloomberg, ByteDance (Lynx renderer, supports 0.9 and adapting to 1.0) [1][4].

## Opinions (not used as facts)
- HN commenter: approach invites security bugs and UI impersonation [4].
- HN: pure JSON avoids JSX-embedding security issues [4].
- My own take in the post: keep A2UI parsing behind a data-layer interface on Android.

## Dropped
- InfoQ says GitHub issue #3535 (Python SDK lacks v1.0 function-call helpers) is open; the issue page shows it closed as completed on 2026-11-06. Contradicted, not used.
- Spec page labels v1.0 "Current"; "stable" wording is taken from the Google blog only.
