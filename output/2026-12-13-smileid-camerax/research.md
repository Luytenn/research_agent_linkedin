# Research: SmileID scales identity verification on CameraX (2026-12-13)

## Why this topic
No CameraX or camera-pipeline topic in memory/topics.md in the last 30 days. The last week of runs was mostly AI agent security; this is a practical Android engineering case study with concrete API choices. The case study is from Nov 11, so it is not breaking news; chosen for relevance and gap in coverage, not recency.

## Facts (from sources)
### [1] SmileID case study (Android Developers Blog, Nov 11, 2026)
- Identity verification for banking and SIM registration; Android is "85% of SmileID's target devices market share", including entry-level phones, regional models and ruggedized POS terminals.
- Before CameraX: stretched previews, rotated sensor orientation, OOM crashes, OEM bugs; low-RAM devices "1 GB or less"; verifications often fell back to static photo uploads over a high-latency REST API.
- Use cases: Preview + ImageAnalysis bound to a lifecycle (liveness, face-in-frame, selfie frame extraction on device).
- ResolutionSelector with target 1200x900 and FALLBACK_RULE_CLOSEST_HIGHER_THEN_LOWER in the sample (CLOSEST_LOWER_THEN_HIGHER mentioned "to cap memory usage"); AspectRatioStrategy RATIO_4_3_FALLBACK_AUTO_STRATEGY.
- Backpressure STRATEGY_KEEP_ONLY_LATEST.
- Cropped face compressed on device; upload size matches the previous system.
- CameraX quirks (DeviceQuirks/CameraQuirks) applied automatically; no device-specific patches needed. Google's Camera and Media Test Lab tests CameraX daily on 190+ physical models.
- Results: 18,000+ device types, 160M+ verifications, 20% pass-rate increase for apps using SmileID SDKs, 4x selfie/liveness pixels "with zero network overhead", adoption 15x in year 1, 20x by year 2 (vs 2-3x before CameraX).

### [2] CameraX Image analysis docs (updated Dec 1, 2026)
- STRATEGY_KEEP_ONLY_LATEST is the default, single-frame buffer, setImageQueueDepth no effect.
- STRATEGY_BLOCK_PRODUCER buffers up to queue depth and "Stalls all bound use cases on the camera device, including Preview, when the queue is full."
- Close ImageProxy in a finally block "so CameraX can deliver subsequent frames"; never close imageProxy.image directly.
- Default ImageAnalysis target 640x480, default format YUV_420_888.

### [3] Better device compatibility with CameraX (Oct 26, 2022)
- Test lab: 150 phone models in 2022 (52 in 2019), two phones per enclosure; over 30 Quirks at that time.
- Used only as background for the quirks mechanism; the current 190+ figure comes from [1].

## Opinions / interpretation (mine)
- The lesson is about explicit defaults (bounded resolution, non-blocking analysis, on-device crop) rather than per-device code.
- Results are self-reported in a vendor case study published by Google; adoption growth is not causally attributable to CameraX alone.

## Not used
- Any claim about SmileID's geographic market (not in fetched sources).
- Exact semantics of ResolutionStrategy fallback constants beyond the case study wording (reference page could not be fetched in full).
- Quote cards from SmileID engineers (text only in images).
