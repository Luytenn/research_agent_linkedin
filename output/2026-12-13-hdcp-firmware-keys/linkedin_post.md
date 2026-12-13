A question about monitor telemetry ended with 12 working HDCP 2.x private keys, pulled from public firmware downloads.

On Dec 10, Xusheng Li of Vector 35 (the Binary Ninja team) published part one of a series on breaking HDCP 2.x. It started with a mundane question: do monitors track what is on screen, like smart TVs' content recognition? A first ChatGPT pass over some firmware found no such behavior, but it spotted an HDCP receiver identity.

Li then told an AI agent to collect as many publicly available monitor firmware images as it could find and inspect them systematically. The result: 814 firmware images, 303 models across 31 brands, and 12 distinct receiver identities with matching private keys. Li reports that all 12 work.

The agent did more than search for strings. It wrote an AEON instruction lifter for Binary Ninja so an obscure chip's code could be decompiled, and it built an HDCP receiver on an FPGA from scratch. With a shared constant recovered from a rooted phone's TEE, the setup decrypted protected HDMI video. Live handshakes showed a Pixio PX278 Wave and a Samsung U32J590 presenting leaked identities.

Pixio confirmed the key is the one its monitor uses and pulled its firmware downloads. LG first assessed the keys as unused default data, then agreed to protect them. DCP, the licensing body, declined to discuss outcomes, and its revocation list contained no revoked receiver IDs. Revoking a shared identity would cut off legitimate owners too.

Nothing here is a new class of bug. A secret inside a downloadable binary was always public. What changed is the cost of finding it: an agent can now crawl hundreds of images and write tooling for an unfamiliar architecture along the way.

What I would take from it:
- Scan release artifacts (firmware, APKs, containers), not only source repos, for key material before you publish them.
- Use per-device secrets that ordinary firmware cannot export, as Li recommends, so one leak doesn't expose a fleet.
- Design rotation and revocation before a leak, or you will not be able to use them after one.

Caveats: this is one researcher's report, only a few monitors were tested live, and the post does not name the model behind the agent.

When did your team last inspect the binaries you ship, not just the code behind them?

#AIAgents #Security #ReverseEngineering #Firmware #SoftwareEngineering

Sources:
1. Breaking HDCP 2.x, Part 1: Keys in the Firmware (Binary Ninja / Vector 35, Dec 10, 2026): https://binary.ninja/2026/12/10/breaking-hdcp-2x-keys-in-the-firmware.html
2. Twelve HDCP 2.x private keys found in monitor firmware across 303 models (Chip Dispatch, Dec 12, 2026): https://chipdispatch.com/articles/twelve-hdcp-2-x-private-keys-found-in-monitor-firmware-across-303-models
3. AI agent cracks HDCP 2.x HDMI encryption using private keys from 303 monitor models (MLQ.ai, Dec 12, 2026): https://mlq.ai/news/ai-agent-cracks-hdcp-2x-hdmi-encryption-using-private-keys-from-303-monitor-models/
