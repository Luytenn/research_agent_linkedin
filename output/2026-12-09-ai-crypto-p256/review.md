# Review: AI-discovered crypto weaknesses and the P-256 CA distrust

| Check | Result | Notes |
|---|---|---|
| Factual accuracy | Pass | Every factual claim traced to a primary source [1]-[5]; secondary-only numbers (CA count, certificate share, Feb 2027 root removal) left out. |
| Originality | Pass | Own framing (lab finding to browser deadline in days) and own checklist; one short quote from NIST. |
| Writing | Pass | Hook first line, short paragraphs, 3 bullets, closing question, 5 hashtags, 2916 characters (< 3,000). |
| Relevance | Pass | AI/Claude news with a concrete engineering action; not covered in the last 30 days. |
| Image quality | Pass | 1920x1080 rendered locally; headline and subtitle reworded twice to remove orphan words; all 5 chips fit (checked visually). |
| Source validity | Pass | Five official sources (Anthropic, Google, Microsoft, NIST, Let's Encrypt) plus SecurityWeek. |

## Fact-check (fact-checker agent definition, applied inline)

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Anthropic and OpenAI joint statement on Dec 5 | [1] | Supported | |
| Found while testing unreleased models, separately | [1] | Supported | |
| Weaknesses in the underlying mathematics, long-standing, not a bug | [1] | Supported | "not a bug" paraphrases "underlying mathematics" |
| Reported to US government first; methods not published | [1] | Supported | |
| NIST PQC standards unaffected; no immediate public threat | [1] | Supported | |
| Algorithms not named | [1][6] | Supported | |
| NSA Dec 2 advisory cited by browsers | [3] | Supported | Edge cites it explicitly; Chrome post links the same timeline |
| Chrome Dec 3, Edge Dec 4; distrust ECDSA P-256 CA keys from 2027-03-15, full-page warning | [2][3] | Supported | |
| Edge change applies to WebView2 apps | [3] | Supported | |
| NIST confident in PQC, re-evaluating quantum-vulnerable algorithms, "aggressively accelerate" | [4] | Supported | |
| Let's Encrypt defaults ECDSA 384 / RSA 3072; ML-DSA and MTCs targeting early Feb 2027 | [5] | Supported | LE says no firm timeline; post says "targeting" |
| US government's Dec 2 announcement referenced the labs' findings | [1] | Supported | |
| "Two days later two browsers had a distrust date" | [2][3] | Partially | Chrome was one day later (Dec 3), Edge two (Dec 4); phrasing "two days later two browsers had" holds by Dec 4 |
| X25519MLKEM768 hybrid key agreement | [2][3] | Supported | |
| Mobile pinning/trust stores advice | n/a | Opinion | author advice |
| P-256 is broken (Schneier source) | [6] | Unsupported | not used |

post_sha256: 9f7a396fb7889824606c9053196468f67e496afee26f22cfd43ecb0d04435ff5

## Facebook publish
Attempted once on 2026-12-09 (02:18 America/Lima): exit 1, Graph API HTTP 400 OAuthException code 190 subcode 463, Page access token expired on 2026-12-08 16:00 PST. Not retried. Status stays draft.
