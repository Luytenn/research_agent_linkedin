Your AI agent should not answer "pick a date" with three paragraphs of text. Google's A2UI 1.0 says it should send a date picker instead.

A2UI is Google's open protocol for generative UI. The agent does not ship HTML or code. It sends declarative JSON that names components from a catalog the app already trusts, and each renderer draws them with its own native widgets. Version 1.0 is the first stable release of the protocol.

The headline change is bidirectional function calls. In 0.9, messages only flowed from agent to renderer. 1.0 adds callRendererFunction and callAgentFunction, so a reservation picker can ask the agent about availability while the user is still on the screen.

The part I like most is the permission model. Every catalog function declares allowedCallers: rendererOnly (the default), agentOnly, or rendererOrAgent. Calls that break the rule are rejected with INVALID_FUNCTION_CALL. Functions marked requiresUserActivation, such as openUrl, can only run from a real user action, so the agent cannot open a link on its own.

Before you upgrade, note the breaking changes:
• "client" and "server" are now "renderer" and "agent"
• Protocol keys use an @ prefix (@path, @call, @accessibility)
• updateDataModel requires a value field, and null deletes a key
• The MIME type is now application/a2ui+json
• Catalogs must declare "protocolVersion": "1.0", or they are treated as 0.9

For Android teams: React, Angular, Lit, Flutter and SwiftUI renderers are listed for 1.0, but the Jetpack Compose renderer is still v0.9.1, with 1.0 "coming soon". If you prototype today, keep the A2UI parsing behind a data-layer interface so the renderer upgrade stays in one place.

Atlassian (Jira work items), Alation and ByteDance (a renderer for Lynx) are named as early adopters.

Would you let an agent decide which screen your users see, as long as it can only choose from your own component catalog?

#AIAgents #GenerativeUI #A2UI #JetpackCompose #AndroidDev

Sources:
1. A2UI 1.0: Build delightful, fast and reliable agentic experiences (Google Developers Blog, 2026-11-11): https://developers.googleblog.com/en/a2ui-10-build-delightful-fast-reliable-agentic-experiences/
2. A2UI v1.0 evolution guide (a2ui.org): https://a2ui.org/specification/v1.0-evolution-guide/
3. A2UI v1.0 specification (a2ui.org): https://a2ui.org/specification/v1.0-a2ui/
4. Google Releases A2UI 1.0 with Bidirectional Function Calls for Agent-Driven Interfaces (InfoQ, 2026-12-07): https://www.infoq.com/news/2026/12/google-a2ui-1
