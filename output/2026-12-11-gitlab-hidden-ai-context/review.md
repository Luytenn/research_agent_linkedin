# Review: 2026-12-11 GitLab hidden AI context block

Fact-check table (fact-checker definition applied inline):
| Claim | Source | Verdict |
|---|---|---|
| Block on every work item page since 19.2 | Blog; MR !240378 | supported |
| Release notes never mentioned it | Blog ("19.x release notes don't mention this") | supported (researcher) |
| Found Dec 10 after own agent flagged hidden instructions; assumed attacker | Blog | supported |
| Visually hidden in HTML | Blog gl-hidden; MR gl-sr-only/gl-hidden | supported (wording covers both) |
| READ README.md/AGENTS.md and FOLLOW | Blog quote; MR | supported |
| glab "required tooling", gitlab.com raw README, ref=HEAD | Blog | supported |
| No admin setting or Duo check | Blog | supported (attributed to researcher) |
| Rationale: context without cloning; 12% -> 72% on one repo | MR !240378 | supported |
| GitLab opened MR to revise wording and link, not an opt-out | StartupHub, Cyberpress | partially (secondary only; post says "reportedly") |
| nginx sub_filter tested on CE 19.2.9 | Blog | supported |
| "This is not malware" | Blog makes no malicious-payload claim; StartupHub "not a hack" | supported as framing |

- Factual accuracy: pass. Fixed hook ("most admins did not know" was unsupported; replaced with the release-notes fact) and attributed the follow-up MR as reported.
- Originality: pass. Own framing (vendor vs attacker prompt injection, visible vs hidden instructions) and engineer takeaways.
- Writing: pass. Hook first line, short paragraphs, 5 hashtags, 2,992 characters.
- Relevance: pass. AI agents, coding agents, engineering automation.
- Image quality: pass. 1920x1080, headline on one line, subtitle wraps on two lines, chips and footer fit.
- Sources: pass. Two primary GitLab pages, the primary researcher post, two independent outlets.
- Facebook publish: failed, exit 1 (Graph API OAuthException 190/463, Page token expired 2026-12-08 16:00 PST). Not retried.
