# Research: AI agent finds 12 HDCP 2.x private keys in public monitor firmware (2026-12-13, America/Lima)

## Why this topic
No prior coverage of HDCP, Binary Ninja or firmware key leaks in memory/topics.md (last 30 days). Published Dec 10,
picked up by trade press Dec 12-13. Fits scope (AI agents, software engineering/security). Recent runs leaned on
agent-benchmark and Claude topics; this is a concrete agent-assisted reverse-engineering case with a general lesson
about secrets in shipped binaries.

## Facts (from primary source unless noted)
- Author: Xusheng Li, Vector 35 (Binary Ninja), "Breaking HDCP 2.x, Part 1: Keys in the Firmware", 2026-12-10. [1]
- Origin: author wondered whether monitors do something like smart-TV automatic content recognition, "asked ChatGPT to
  inspect some firmware"; it "found no such behavior" but "spotted the HDCP identity that started this investigation". [1]
- Agent told to "collect as many publicly available monitor firmware images as it could find and inspect them
  systematically". Reached 814 distinct firmware images, 303 models across 31 brands. [1][2][3]
- 12 distinct receiver identities and matching private keys; "All 12 leaked HDCP private keys work." [1][3]
- Agent implemented AEON instruction lifting for Binary Ninja; agent took on implementing HDCP in FPGA (ZCU104) from scratch (>24 h wall time). [1][3]
- LC128 global constant recovered from a rooted OnePlus 7 Pro TEE (~5.5 h root via n-day); constant appears in 627 firmware files. [1][3]
- Live handshakes: Pixio PX278 Wave and Samsung U32J590 presented leaked identities; LG 27GR83Q-B presented a different certificate. [1][2]
- Pixio confirmed exposed identity/key is the one its monitor uses; timeline: acknowledged, pulled firmware downloads. [1][2][3]
- LG timeline: assessed as unused default data / low risk (Oct 22), production keys separate, agreed to protect default keys (Nov 11), confirmed and planned solution (Nov 25). [1]
- DCP "does not discuss testing, compliance, or legal outcomes with outside parties"; SRM had no revoked receiver IDs. [1][2][3]
- Revocation would affect legitimate owners of affected models. [2][3]
- Author recommendations: per-device secrets, authenticated updates, key ordinary firmware cannot export, move beyond RSA-1024. [1]
- Agent's model not named in the post. Netflix capture withheld "out of an abundance of caution". [1]

## Opinions / interpretation (ours, labelled in post)
- The bug class is old (secret in a downloadable binary); the change is the cost of finding it.
- Takeaways: scan release artifacts, per-device secrets, design rotation/revocation ahead.

## Dropped / not used
- Brand-level counts (Samsung 71, LG 68, ...) — supported in [1] but not needed.
- "ChatGPT missed the key" (from an early fetch summary) — contradicted by [1]; ChatGPT spotted the identity.
- Tom's Hardware article not fetchable (URL too long); Tech Bytes summary of it consulted only for cross-check, not cited.
- "Li withheld the raw keys" (MLQ.ai) — not explicitly stated in [1]; dropped.
