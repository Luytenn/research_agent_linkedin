# Research: Claude Code 2.1.339 / 2.1.340 guardrail changes (2026-12-08)

## Why this topic
Last 30 days in memory/topics.md: Kotlin 2.5.0, prompt injection against coding agents, Compose 1.13, Android 18 beta 1.
Claude / Claude Code has not been covered. Two releases shipped on 2026-12-07 and 2026-12-08 that change permission
behaviour for unattended runs, which is practical and new. Related to, but distinct from, the prompt-injection post
(that one was about an attack campaign; this one is about product guardrail changes).

## Facts (from primary sources)
- 2.1.340, 2026-12-08 (changelog): "Changed accept edits mode to ask before every `mv`; headless, background and scheduled runs in that mode now need an allow rule such as `Bash(mv *)`".
- 2.1.340: "Changed auto mode to block browser and simulator actions from MCP servers, such as Playwright clicks, when its safety check flags them, even if a rule allows them".
- 2.1.340 also: `lockedEffortLevel` managed setting; computer use on macOS 15+ works in the background; gateway `managed.require_loaded_settings`.
- 2.1.339, 2026-12-07 (changelog and GitHub release): "Added a warning that auto mode's built-in safety check is ending, in sessions that connect to Anthropic directly or through a gateway and don't get the server-side check that replaces it"; and a warning "about what will change for hooks that edit tool input after auto mode's built-in safety check ends".
- Permission modes doc: acceptEdits "auto-approves common filesystem Bash commands: `mkdir`, `touch`, `rm`, `rmdir`, `mv`, `cp`, and `sed`" (doc not yet updated for the 2.1.340 `mv` change at time of research).
- Permission modes doc, "Server-side classifier review": Claude Code can ask the server to check actions "as part of the session's model requests, in place of sending its own classifier requests"; covers direct API, cloud providers, gateways, cloud sessions, with minimum versions.
- Classifier billing doc: gateway must forward the `anthropic-beta` header and `safeguards` body field unchanged and keep `safeguard_results` in responses; `/status` shows an "Auto mode server" row (Enabled / Disabled); when the API stops accepting fallback classifier requests behind a gateway, "you approve each action auto mode would check".
- Claude blog (2026-08-07, updated 2026-10-22): auto mode routes each tool call through a classifier; default for new sessions on Pro, Max and Team from 2026-08-14.

## Secondary coverage
- havoptic.com release tracker lists 2.1.334 to 2.1.337 for Dec 1 to 4; not cited (aggregator).
- GitHub releases page showed v2.1.339 as Latest; v2.1.340 not yet listed there at research time. Changelog is the source for 2.1.340.

## Opinions (author's)
- Moving the safety check server-side is a sensible direction; it makes the gateway/proxy part of the agent's safety story.
- Recommended actions: audit headless accept-edits runs for `mv`, check `/status`, test gateway pass-through.
