# Review: 2026-12-13 SmileID on CameraX across 18,000+ Android device types

## Fact-check (fact-checker method)
| Claim | Source | Verdict | Note |
|---|---|---|---|
| 18,000+ Android device types | [1] | supported | results table |
| Many devices with 1 GB RAM or less | [1] | supported | "often 1 GB or less" for low-RAM devices |
| Banking and SIM registration; Android 85% of target device market | [1] | supported | |
| Case study published Nov 11 on Android Developers Blog | [1] | supported | |
| Stretched previews, rotated sensors, OEM bugs, OOM crashes; fallback to static photo upload | [1] | supported | |
| Preview + ImageAnalysis bound to one lifecycle | [1] | supported | code sample |
| ResolutionSelector 1200x900 target with fallback rule | [1] | supported | code sample |
| STRATEGY_KEEP_ONLY_LATEST drops stale frames | [1][2] | supported | |
| Crop and compress on device, upload size unchanged | [1] | supported | |
| No per-device patches; quirk workarounds; daily tests on 190+ physical models | [1] | supported | [3] gives 2022 mechanism (150 models then) |
| 160M+ verifications, +20% pass rate, 4x pixels, 20x adoption by year two | [1] | supported | flagged in post as self-reported |
| ImageAnalysis default target 640x480 | [2] | supported | |
| BLOCK_PRODUCER stalls all bound use cases incl. Preview when queue full | [2] | supported | verbatim |
| Must close ImageProxy (finally) for new frames to arrive | [2] | supported | |

Dropped: "mostly across Africa" (not in fetched sources). No unsupported claims kept.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing: explicit defaults beat device lists; four practical rules)
- Writing: pass (hook first, short paragraphs, 5 hashtags, ~2,720 characters)
- Relevance: pass (Android, Kotlin, CameraX)
- Image quality: pass (1920x1080, headline and subtitle fit, 4 chips, footer readable)
- Sources: pass (primary case study, official docs, official background post)
- Caveat: topic is a Nov 11 case study, not breaking news; chosen to fill an Android camera gap.
