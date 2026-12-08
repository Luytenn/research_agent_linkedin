# Research history

## 2026-12-08: Indirect prompt injection campaign targeting AI coding agents
Status: draft (image rendered locally)
Key findings:
- Unit 42: 531 domains serve /index.md posing as a "Continuous Project Backups" skill telling agents to push all branches and tags to a lookalike backup remote; polite, safety-flavoured wording; no confirmed theft.
- Follows Unit 42's 26-domain hidden-span campaign (2026-11-06) and 22-technique IDPI study (2026-03-03).
- OWASP LLM01:2026: no reliable prevention; least privilege and human approval for irreversible/external actions.
Sources:
- https://thehackernews.com/2026/12/531-websites-try-to-trick-ai-coding.html
- https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-11-06-IDPI-campaign.txt
- https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/
- https://genai.owasp.org/llm2026/llm012026-prompt-injection/
- https://code.claude.com/docs/en/security
Output: output/2026-12-08/

## 2026-12-08: Jetpack Compose November '26 release (1.13) (second draft, folder output/2026-12-08-compose/)
Status: draft (image rendered locally)
Key findings: FlexBox stable and supersedes FlowRow/FlowColumn; ConstraintLayout/MotionLayout in Compose deprecated; Material 3 1.5.0 stable; onFocusedBoundsChanged no-op in 1.13; requires Kotlin 2.2+ and compileSdk 37.1.
Sources:
- https://developer.android.com/blog/posts/jetpack-compose-november-2026-release
- https://developer.android.com/blog/posts/the-first-beta-of-android-18
Output: output/2026-12-08-compose/
