# Review (2026-12-09, ClickFix campaign abusing OpenCode)

## Fact check (fact-checker method)
| Claim | Source | Verdict |
|-------|--------|---------|
| Microsoft documented the campaign on December 8 | [1][2] | supported |
| Compromised site, crypto prices, fake CAPTCHA, Win+R paste Enter | [1][2] | supported |
| Fake "PDF Viewer" extension, no PDF code | [1][2] | supported |
| Cookies, up to 5,000 history entries, visible tab, form fields, remote JS | [1][2] | supported |
| Chrome, Edge, Brave, Opera | [1][2] | supported |
| Runner downloads OpenCode if missing, config permissions "allow", automatic approval, free-tier models, per-device prompt from attacker server | [1] | supported |
| Fallback prompt titled "Emergency backup stage 1/3", system details + Chrome/Edge cookie DBs, zip, upload | [1][2] | supported |
| Hourly task PDFViewerMaintenance reinstalls; removing extension alone insufficient | [1][2] | supported |
| OpenCode is not vulnerable, it is abused | [1][2] | supported (sources describe it as legitimate and abused; neither reports a vulnerability) |
| Prompts retask devices without new code; backup framing likely lowers refusal rates | [1] | supported (Microsoft's interpretation, attributed in the post) |
| OpenCode base policy allows most actions unless rules are added | [3] | supported (all allowed except .env reads ask) |
No numbers without a source. Takeaway bullets are labelled as the author's view.

## Checklist
- Factual accuracy: pass
- Originality: pass (own framing and takeaways; no copied text beyond short quoted prompt title)
- Writing: pass (hook first line, short paragraphs, 3 bullets, question, 5 hashtags, 2940 characters)
- Relevance: pass (AI agents, coding agents, engineering security)
- Image quality: pass (1920x1080; first render left a one-word orphan in the subtitle, re-rendered with a shorter subtitle; all text readable)
- Sources: pass (one primary research report, one independent secondary, official OpenCode docs, Microsoft background post)

## Facebook publish
Attempted once at 2026-12-09 10:18 (America/Lima): exit 1, Graph API OAuthException 190/463, Page access token expired 2026-12-08 16:00 PST. Not retried. Status stays draft.
