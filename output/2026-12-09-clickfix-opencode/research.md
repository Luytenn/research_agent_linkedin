# Research (2026-12-09): ClickFix campaign tasks a legitimate coding agent (OpenCode)

## Why this topic
Published 2026-12-08 by Microsoft Threat Intelligence. Not covered in the last 30 days. Related earlier drafts (FBI PSA on AI-agent-driven attacks, 2026-12-08; indirect prompt injection against coding agents, 2026-12-08; Entra Agent ID governance, 2026-12-09) cover attackers using their own agents, hijacking a victim's agent through web content, and enterprise governance. This is a different, new pattern: attackers install a legitimate agent on the victim's machine as a post-exploitation tool ("living off the land" with an agent).

## Facts (from sources)
- Lure: compromised site wln[.]ink, fake reCAPTCHA promising crypto prices, Win+R / Ctrl+V / Enter runs PowerShell. [1]
- Downloader i.ps1 to %TEMP%, Unblock-File, dot-sourced. Installer pulls a "PDF Viewer" extension from GitHub into %LOCALAPPDATA%\PDFViewer. [1]
- Extension "PDF Viewer" 1.0.5, no PDF code; cookies, up to 5,000 history entries, visible-tab capture, form fields, strips CSP, runs remotely supplied JS; Chrome, Edge, Brave, Opera; installed via junction + headless browser + CDP, Secure Preferences HMAC recalculated. [1][2]
- run-ai.ps1 fetches per-device JSON tasking (prompt, models, settings, completion marker), falls back to prompt-default.json in the repo; downloads OpenCode if absent; writes config with permissions "allow" pointed to by OPENCODE_CONFIG; runs with automatic approval and prompt.md; free-tier models (opencode/big-pickle and others); retries and model fallback. [1]
- Fallback prompt "Emergency backup stage 1/3: system info + browser cookies": host details, Chrome/Edge cookie DBs, zip, upload. Separate wallet/seed/2FA prompt exists but not observed in this Windows campaign. [1][2]
- Persistence: hourly scheduled task PDFViewerMaintenance reruns installer, repairs extension, refreshes runner. Removing the extension alone is not enough. [1][2]
- Microsoft does not describe OpenCode as vulnerable; it is legitimate and abused. [1][2]
- OpenCode docs: base policy allows all actions except reading .env files (ask); no default prompt for external_directory. [3]
- ClickFix background: social-engineering technique where users paste commands themselves; Microsoft reported thousands of devices affected per month in early 2025. [4]

## Opinions / interpretation (Microsoft)
- Prompt files let attacker retask devices without changing code; "emergency backup" framing likely reduces model refusal rates. [1]

## Own analysis (labelled as such in the post)
- Detection should key on how an agent is launched (unattended, blanket allow, auto-approve, foreign prompt file), not on its presence.
- Managed fleets should set deny/ask rules for agent permissions.
