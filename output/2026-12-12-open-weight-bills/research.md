# Research: US House open-weight AI proposals (TRACE Act, SAFE AI Act draft)

Date: 2026-12-12 (America/Lima). Category: AI.

## Why this topic
Not covered in the last 30 days (memory/topics.md has no AI-policy/open-weight legislation entry). Both proposals surfaced Dec 2 to Dec 11 and drew wide developer reaction (Hacker News, X), with viral claims that go beyond the text. Relevant to engineers who pull open models from Hugging Face/GitHub.

## Facts (primary text)
### TRACE Act (Gottheimer D-NJ, Moolenaar R-MI), introduced Wed Dec 9, 2026
- Press release: platforms "like Hugging Face and GitHub" would register anyone who uploads or downloads powerful AI models, agents and hacking tools developed by foreign adversaries including China. Names ARTEX as an example tool downloadable anonymously today.
- Bill text (Sec. 2(f)): covered platform = online service hosting/distributing a covered model for download, US-based or serving US users. Covered model = foundation model, AI agent or tool developed or provided by a "foreign entity of concern" (42 U.S.C. 18741(a)), or derived from such a foundation model; foundation models also need: parameters >= Commerce threshold, OR designated by Secretary, OR uploader declares trained/tuned/marketed for a covered use (offensive cyber op or CBRN weapon). Tool = software/datasets enhancing covered use or removing safeguards.
- Sec. 2(a): before upload/download. Downloaders: name, country, affiliation, verified email and phone, payment info if applicable. Individual uploaders: government ID. Org uploaders: formation docs, EIN, beneficial owners.
- Sec. 2(b): delete within 2 years after last account access; encryption; 30-day breach notice; no sale, ads or AI training use.
- Sec. 2(d): platforms up to $50,000 per violation; users who knowingly give false info up to $10,000 per violation; safe harbor (written compliance program, 10 business days to act on reports, good-faith reliance).
- Sec. 2(a),(c): Commerce (OICTS) within 1 year of enactment sets registration rule and parameter thresholds, updated at least annually; NIST consulted on security standards.
- Sec. 2(e): no access denial to compliant users, no registration for non-covered models, no pre-approval of uploads.
- Semafor (Dec 9): "know your customer" bill; countries of concern include China, Iran, North Korea; Commerce writes and enforces rules; Brad Smith (Microsoft) floated a similar idea the day before.

### SAFE AI Act (Jacobs D-CA, Maloy R-UT, Beyer D-VA), discussion draft released Dec 2, 2026
- Not introduced; formal introduction planned in the 120th Congress (Nextgov, Dec 4).
- Sponsors: publish safety frameworks, follow them, independent evaluation, civil penalties; federal floor, does not preempt states.
- Draft text: frontier model >= 10^26 operations (cumulative fine-tuning counts; derived models count unless shown to lack threshold capability); covered developer spent >= $100,000,000 on training (fact-checker reads "in the aggregate"; an earlier read paraphrased a 12-month window; post uses the conservative wording). Derived-model developers spending >= $10M also covered.
- Sec. 202(g): safety requirements cover weight release; pre-release evaluation after foreseeable modification (mitigation removal, fine-tuning); no weight-release restriction "not based on the capabilities of the model within a covered risk domain".
- Sec. 205(b)(8): developer frameworks must state capability thresholds beyond which weights will not be released.
- CAISI: draft makes it a Commerce unit separate from NIST, Senate-confirmed Director (Nextgov calls it NIST's CAISI; noted as a difference, post avoids the detail).
- Title VII (Secs. 701-703, incl. "Release of model weights pending remediation", civil penalties) listed in table of contents only; not readable via the tools available.

## Opinions / claims (not facts)
- X post (Alexey Fateev, Dec 10): "$10M/DAY fines on US weights" and "$10,000 USER FINES for downloading Qwen or DeepSeek off Hugging Face without ID". The $10,000 figure in TRACE applies to knowingly false information; the $10M/day figure was not found in the readable SAFE AI text.
- Hugging Face leaders (Delangue, Wolf) reportedly criticized both proposals (aggregator reporting; not used in post).
- Axios (Dec 11): 33 advocacy groups back SAFE AI (not verified, not used).

## Contradictions / gaps
- CAISI location: draft (separate from NIST) vs Nextgov (NIST's CAISI).
- $100M threshold window: "aggregate" vs "preceding 12 months" between two readings; post avoids a period.
- congress.gov page (H.R. 11301 per secondary reporting) blocked by robots; bill number not used in post.
- Direct PDF download blocked by this environment's network policy (curl 403), so Sec. 702-703 unreadable.
