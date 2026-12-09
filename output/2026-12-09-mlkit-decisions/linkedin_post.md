Not every on-device AI feature needs to generate text. Sometimes you just need a calibrated yes or no.

On December 8, Google released the ML Kit GenAI Decisions API in alpha (com.google.mlkit:genai-decision:1.0.0-alpha1). It runs Gemini Nano 4 through Android AICore and answers closed-set questions instead of writing prose.

There are three question types. BooleanQuestion for yes/no ("Does this message need a reply today?"), ChoiceQuestion to pick one of 2 to 26 options, and ScoreQuestion for a 2 to 10 level rating. Every answer comes back as probabilities from 0.0 to 1.0 plus a confidence value, so your code sets the threshold rather than parsing free text.

Why it matters: the model scores the candidate answers in a single pass instead of decoding tokens. Google reports a 3.8x to 5.5x speedup and roughly half the energy compared with generating an equivalent text answer, and warm single-question text decisions in "under several hundred ms on most devices". No model weights ship in your APK; AICore downloads the model on first use.

The use cases Google names are practical ones: decide locally whether a message is worth a cloud LLM call, check live camera frames (is this receipt legible, is this portrait framed), and route an intent to a screen or tool offline, escalating when confidence is low.

What I would plan for before touching it:
• It is alpha: no SLA, no deprecation policy, breaking changes allowed.
• Foreground only. AICore blocks background use, so no WorkManager classification jobs.
• Only devices with Gemini Nano 4. checkStatus() returns UNAVAILABLE elsewhere, so a rules or cloud fallback is mandatory, not optional.
• Treat confidence as a first-class output. The docs suggest doing nothing when confidence is low (for example below 0.3).

My take: put it behind a small domain interface (say, a MessageTriage use case) with the on-device, cloud and rules implementations injected by Hilt. Then the alpha churn stays in one data-layer class and your ViewModels never learn which engine answered.

Would you gate cloud LLM calls with an on-device classifier, or is the extra complexity not worth it yet?

#AndroidDev #OnDeviceAI #GeminiNano #MLKit #Kotlin

Sources:
1. Fast, trusted calibrated on-device decisions with the new ML Kit Decisions API (Android Developers Blog, 2026-12-08): https://developer.android.com/blog/posts/fast-calibrated-on-device-decisions-ml-kit-decisions-api
2. ML Kit GenAI Decisions API for Android (Google for Developers docs): https://developers.google.com/ml-kit/genai/decision/android
3. On-device structured decisions in Google AI Edge Gallery (Google Developers Blog, 2026-12-08): https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/
4. Gemini Decisions API announcement (Google Blog, 2026-11-11): https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/
