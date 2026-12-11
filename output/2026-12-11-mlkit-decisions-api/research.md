# Research: ML Kit GenAI Decisions API (Alpha), 2026-12-11

## Why this topic
Released December 8, 2026 on the Android Developers Blog. Not in memory/topics.md for the last 30 days.
The 2026-12-10 "decision models as agent tool-call guards" post covered cloud decision models (Gemini Decision 1, Jev, Clef) as security guards for agents; this one covers the on-device Android API and how to integrate it, which is a different audience and angle.

## Facts (from sources)
- Alpha, announced 2026-12-08 by David Chou (PM, Android Intelligence). Dependency `com.google.mlkit:genai-decision:1.0.0-alpha1`, minSdk 26. [1][2]
- Runs Gemini Nano 4 (built on Gemma 4) through Android AICore; no model weights bundled in the app. [1][3]
- Scores predefined answers in a single pass for text and image inputs, without decoding text. [1][3]
- Primitives: BooleanQuestion, ChoiceQuestion (2 to 26 options), ScoreQuestion (2 to 10 levels; level i has value i). [2]
- Results: calibrated probabilities 0.0 to 1.0 plus confidence (0.0 even tie, 1.0 all mass on one answer). Boolean value = probabilityTrue >= threshold, default 0.5. No built-in cutoff for Choice/Score; guide example checks confidence (0.3). [1][2]
- Warm single-question text decisions: under several hundred ms on most devices. 3.8x to 5.5x speedup vs decoding equivalent text; blog says 50% energy reduction, AI Edge post says over 50% less energy. No device/method details published. [1][3]
- Foreground only: AICore blocks background use (BACKGROUND_USE_BLOCKED). [1][2]
- Unsupported devices return FeatureStatus.UNAVAILABLE; first use may need a model download and network. [2]
- Fallback: rules or cloud Gemini Decisions API (launch post). Prompt API for open-ended generation. [1]
- No batch API during Alpha; one request can hold several questions about a shared context. [2][3]
- Not subject to any SLA or deprecation policy. [2]
- Errors: NOT_AVAILABLE, BUSY, REQUEST_TOO_LARGE, NOT_SUPPORTED, AICORE_INCOMPATIBLE, RESPONSE_PROCESSING_ERROR, BACKGROUND_USE_BLOCKED, CANCELLED. [2]
- Demos: Decision Lab in Google AI Edge Gallery (AI Dino Run, Photo Check). [3]
- Device support page lists Gemini Nano 4 devices (Pixel 10/11, Galaxy S25/S26, and others) but no dedicated Decisions list. [4]

## Opinions (author's, labelled in the post)
- Wrap behind a domain interface with an on-device implementation and fallback; keep thresholds in config.
- Expect breaking changes during Alpha.
- Not suitable for WorkManager jobs while foreground-only.

## Sources
See sources.md.
