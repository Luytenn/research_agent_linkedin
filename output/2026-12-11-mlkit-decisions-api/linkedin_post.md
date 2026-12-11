Not every on-device AI feature needs to generate text. Sometimes you only need a calibrated "yes, 0.91".

On December 8, Google released the ML Kit GenAI Decisions API in Alpha (com.google.mlkit:genai-decision:1.0.0-alpha1, minSdk 26). It runs Gemini Nano 4 through Android AICore, so no model weights ship in your APK. Instead of decoding a response token by token, it scores predefined answers for text and image inputs in a single pass.

Three primitives:
- Boolean: "Does this message need a reply today?"
- Choice: pick one of 2 to 26 options, such as an expense category.
- Score: rate on 2 to 10 levels, such as receipt legibility.

Each result has calibrated probabilities (0.0 to 1.0) and a confidence value. Google says warm single-question text decisions take under several hundred milliseconds on most supported devices, and that single-pass scoring is 3.8x to 5.5x faster and uses at least 50% less energy than generating equivalent text. Google doesn't publish the devices or method behind those numbers, so measure on your own.

What I'd check before putting it in a feature:

1. Thresholds are your product decision. A Boolean result is true when probabilityTrue >= threshold, and the default is 0.5. Choice and Score results have no built-in cutoff, so read confidence before acting on them.

2. Score values are 0-based. Level i has value i, so a three-level scale runs from 0 to 2.

3. It is foreground only. AICore blocks background calls with BACKGROUND_USE_BLOCKED, so not in a WorkManager job yet.

4. Plan the unavailable path. Unsupported devices report UNAVAILABLE, and the model may need a download on first use. Google's launch post suggests falling back to rules or the cloud Gemini Decisions API.

5. There is no batch API during Alpha. One request can ask several questions, but each input needs its own decide() call.

6. It is Alpha, with no SLA or deprecation policy, so I'd expect breaking changes.

In a Clean Architecture app, I'd hide it behind a small domain interface with an on-device implementation and a fallback, and keep thresholds in config so you can tune them without touching the use case.

Takeaways:
- Use Decisions for bounded gates, routing and scoring. Use the Prompt API for open-ended output.
- Treat calibrated probabilities as an input to a threshold you own and test.
- Ship the fallback first.

Where would a calibrated on-device yes/no replace a heuristic in your app?

#AndroidDev #MLKit #GeminiNano #OnDeviceAI #Kotlin

Sources:
1. Android Developers Blog, Dec 8, 2026: https://developer.android.com/blog/posts/fast-calibrated-on-device-decisions-ml-kit-decisions-api
2. ML Kit GenAI Decisions API guide (Android): https://developers.google.com/ml-kit/genai/decision/android
3. Google Developers Blog, Dec 8, 2026 (Decision Lab in AI Edge Gallery): https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/
4. ML Kit GenAI overview and device support: https://developers.google.com/ml-kit/genai
