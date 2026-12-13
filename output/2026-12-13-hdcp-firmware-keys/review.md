# Review: 2026-12-13 AI agent finds HDCP 2.x keys in public monitor firmware

## Fact-check (fact-checker method, against primary source [1])
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Xusheng Li, Vector 35, part one, Dec 10 | [1] | supported | |
| Started from a content-recognition/telemetry question; ChatGPT found no such behavior but spotted an HDCP identity | [1] | supported | earlier summary said ChatGPT missed the key; corrected |
| Agent told to collect and inspect public firmware systematically | [1] | supported | quoted |
| 814 images, 303 models, 31 brands, 12 identities with keys, all 12 work | [1][2][3] | supported | |
| Agent wrote AEON lifter for Binary Ninja; built HDCP receiver on FPGA from scratch | [1][3] | supported | |
| Shared constant from rooted phone's TEE; decrypted protected HDMI video | [1][3] | supported | |
| Pixio PX278 Wave and Samsung U32J590 presented leaked identities | [1][2] | supported | |
| Pixio confirmed and pulled firmware downloads | [1][2][3] | supported | timeline row |
| LG: unused default data, then agreed to protect | [1] | supported | author's summary of LG |
| DCP declined to discuss; no revoked receiver IDs | [1][2] | supported | |
| Revocation would cut off legitimate owners | [2][3] | supported | |
| Per-device secrets that firmware cannot export (Li recommends) | [1] | supported | |
| Few monitors tested live; model not named | [1] | supported | |

## Checklist
- Factual accuracy: pass (all numbers traced to [1]; one wrong intermediate summary caught and corrected; raw-key withholding claim dropped)
- Originality: pass (own angle: the cost of finding shipped secrets collapsed; three engineering takeaways)
- Writing: pass (hook first, short paragraphs, 5 hashtags, 2,985 characters)
- Relevance: pass (AI agents, security engineering, applies to APK/firmware/container releases)
- Image quality: pass (1920x1080, headline and subtitle fit, 4 chips, footer readable)
- Sources: pass (3 sources, one primary; secondary sources agree with primary)
