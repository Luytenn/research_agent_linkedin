# Research history

## 2026-12-08: Android Studio Stingray 1 Canary, AGP 9.6 test suites (sixth draft, folder output/2026-12-08-studio-stingray/)
Status: draft (image rendered locally)
Key findings: Canary 5 on 2026-12-03 with AGP 9.6.0-alpha08; experimental testOptions.customSuites (own source set, deps, JUnit Platform engines, variants), opt-in android.experimental.testSuiteSupport=true, needs AGP 9.6.0-alpha03+, Gradle 9.7.1+, JDK 17; Studio doesn't support custom suites yet; always rerun, no build cache; check needs withTestTaskProviders. Also Model Assignment and Compose Preview Screenshot Testing in release notes.
Sources:
- https://developer.android.com/studio/preview/features
- https://developer.android.com/studio/preview/test-suites
- https://developer.android.com/studio/preview/unit-test-suites
- https://androidstudio.googleblog.com/2026/12/android-studio-stingray-1-canary-5-now.html
- https://androidstudio.googleblog.com/2026/11/android-studio-stingray-1-canary-1-now.html
Output: output/2026-12-08-studio-stingray/

## 2026-12-08: Claude Code 2.1.339/2.1.340 guardrail changes (fifth draft, folder output/2026-12-08-claude-code-guardrails/)
Status: draft (image rendered locally)
Key findings: 2.1.340 (Dec 8) accept edits asks before every mv, unattended runs need Bash(mv *) allow rule; auto mode blocks flagged MCP browser/simulator actions even if allowed by a rule; 2.1.339 (Dec 7) warns that auto mode's built-in safety check is ending in favour of the server-side check; gateways must forward anthropic-beta + safeguards and keep safeguard_results; /status shows Auto mode server row.
Sources:
- https://code.claude.com/docs/en/changelog
- https://github.com/anthropics/claude-code/releases
- https://code.claude.com/docs/en/permission-modes
- https://code.claude.com/docs/en/auto-mode-classifier-billing
- https://claude.com/blog/auto-mode-default-in-claude-code
Output: output/2026-12-08-claude-code-guardrails/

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
