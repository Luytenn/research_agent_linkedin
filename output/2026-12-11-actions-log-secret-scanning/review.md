# Review

Fact-check (fact-checker method, each claim checked against the cited primary source):

| Claim | Source | Verdict |
|---|---|---|
| GA on Dec 8; public preview Nov 9 | 1, 2 | supported |
| Scans log when run completes, provider patterns, filter location:actions-logs | 1 | supported |
| GHEC with Secret Protection or Advanced Security; enterprise owner enables; off by default | 1, 2 | supported |
| No backfill of earlier runs | 1, 2 | supported |
| Generic, custom, AI-detected secrets excluded | 1, 2 | supported |
| Private/internal: max 10 alerts per secret type per workflow, closed alerts count | 1 | supported |
| Alert does not remove credential from log | 1 | supported |
| Gheist documented Oct 25; >13,500 branches, 850+ accounts; stolen tokens | 3 | supported |
| base32 encoding because masking applies only to verbatim values | 3 | supported |
| Log pulled via API, run deleted seconds later; no attacker domain | 3 | supported |
| GitHub's notes don't say it detects encoded secrets | 1, 4 | supported |
| Hardening list and "deleting run/branch doesn't undo exposure" | 3 | supported |

Dropped/softened: image subtitle "Encoded leaks still slip by" replaced with "Know what it misses" (detection of base32 is not stated either way by GitHub; inference avoided). Hook reworded for the same reason.

- Factual accuracy: pass
- Originality: pass (own framing: accidental leak detection vs deliberate exfiltration, checklist)
- Writing: pass (hook first line, short paragraphs, 2,993 characters, 5 hashtags)
- Relevance: pass (software engineering automation, CI security)
- Image quality: pass (1920x1080, headline and subtitle fit, checked visually; re-rendered once with a more accurate subtitle)
- Sources: pass (2 primary GitHub, 1 primary research, 1 reputable news)

Facebook publish: failed, exit 1, Graph API OAuthException 190/463 (Page token expired 2026-12-08 16:00 PST). Not retried.
