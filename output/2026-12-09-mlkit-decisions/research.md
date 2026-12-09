# Research: ML Kit GenAI Decisions API (alpha)

Date: 2026-12-09 (America/Lima). Category: Android.

## Why this topic
Not covered in the last 30 days (memory/topics.md). Published 2026-12-08 on the Android Developers Blog, the newest post there.
Earlier drafts covered Android 18, QPR2, ProfilingManager, Play adaptive quality, Compose and Kotlin; none covered on-device GenAI APIs.

## Facts (from sources)
- Alpha, `com.google.mlkit:genai-decision:1.0.0-alpha1`, minSdk 26 [1][2]. No SLA or deprecation policy; may break compatibility [2].
- Runs Gemini Nano 4 (built on Gemma 4) via Android AICore; no model weights bundled in the app [1][3]. Online on first use to download the model [2].
- Question types: BooleanQuestion (threshold 0.0 to 1.0, default 0.5), ChoiceQuestion (2 to 26 options), ScoreQuestion (2 to 10 levels) [2]. Probabilities 0.0 to 1.0 plus confidence 0.0 to 1.0 [1].
- Single pass scoring without decode; 3.8x to 5.5x speedup and 50% energy reduction vs decoding equivalent text [1] ("over 50% less energy" in [3]). Warm single-question text decisions "under several hundred ms on most devices" [1][3].
- Foreground only, AICore blocks background use; error codes include NOT_AVAILABLE, BUSY, REQUEST_TOO_LARGE, NOT_SUPPORTED, BACKGROUND_USE_BLOCKED [1][2].
- Unsupported devices: checkStatus() returns UNAVAILABLE; fall back to rules or cloud Gemini Decisions API [1][2].
- Docs suggest doing nothing when confidence is low, e.g. below 0.3 [2].
- Use cases: gating cloud spend, validating live camera input, routing local intents [1]. Demos in AI Edge Gallery Decision Lab: Photo Check, AI Dino Run [1][3].
- Cloud counterpart Gemini Decisions API (gemini-decision-1) announced 2026-11-11; up to 255 choice options, $0.10 per 1M input tokens [4] (context only, not used in post).

## Opinions
- Post "My take": wrap behind a domain use case with Hilt-injected on-device/cloud/rules implementations. Author opinion, labelled.
