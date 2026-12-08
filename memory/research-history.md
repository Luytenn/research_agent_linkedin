# Research history

## 2026-12-08: Kotlin 2.5.0 (fourth draft, folder output/2026-12-08-kotlin25/)
Status: draft (image rendered locally)
Key findings: released 2026-12-02; unused return value checker on by default (check mode, warnings); pre-JDK-17 compiler runtime is an error, bypass removed in 2.5.20; min AGP 8.8.2, Gradle 8.14 to 9.8.1; name-based destructuring only-syntax default; Kotlin/Wasm Stable; Swift export Beta; full value classes experimental.
Sources:
- https://kotlinlang.org/docs/whatsnew25.html
- https://kotlinlang.org/docs/releases.html
- https://kotlinlang.org/docs/unused-return-value-checker.html
- https://tproger.ru/news/jetbrains-vypustila-kotlin-2-5-0-so-stabilnym-kotlin-wasm-i-jav
Output: output/2026-12-08-kotlin25/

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

## 2026-12-08: Android 18 beta 1 behavior changes (third draft, folder output/2026-12-08-android18/)
Status: draft (image rendered locally)
Key findings: implicit URI grants stop for API 38+; sync on value-based classes blocked; MessageQueue reflection returns null; sealed-class checks at load; addPermission deprecated; soft memory limits for background services; developer verification global January 2027.
Sources:
- https://developer.android.com/blog/posts/the-first-beta-of-android-18
- https://developer.android.com/blog/posts/android-developer-verification-2027
- https://developer.android.com/blog/posts/porter-cut-anrs-memory-use-profiling-manager
Output: output/2026-12-08-android18/
