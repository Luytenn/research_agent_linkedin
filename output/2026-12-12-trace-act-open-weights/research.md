# Research: TRACE Act, KYC for downloads of some open-weight models (2026-12-12)

## Why this topic
Not covered in the last 30 days (memory/topics.md has no TRACE Act or open-weight KYC entry). Introduced Dec 9, 2026 and widely discussed Dec 10 to 12. Many summaries misstate the scope (size threshold as an independent trigger), so a reading of the bill text adds value for engineers who ship open weights.

## Facts (with source)
- Introduced Wednesday Dec 9, 2026 by Reps. Josh Gottheimer (NJ-5) and John Moolenaar (MI-2); release describes it as bipartisan. [press release]
- Release: would require "open source platforms like Hugging Face and GitHub to register anyone who uploads or downloads" powerful AI models, agents and hacking tools developed by foreign adversaries including China. [press release]
- Bill number H.R. 11301: reported by Bankless/Yahoo (and DigIntoAI, citing congress.gov). The sponsor PDF shows a blank number. congress.gov is robots-blocked, not verified directly. [Bankless]
- Covered model: developed or provided by a "foreign entity of concern" (by reference to 42 U.S.C. 18741(a)) or derived from one, AND (for foundation models) total parameters at or above a Commerce level, OR Commerce designation, OR uploader declares training/tuning/marketing for a covered use (offensive cyber operation or CBRN weapon). A US model with no such link is not covered. [bill text; Latent Space reads it the same way]
- "Derived": fine-tuning, distilling, merging, quantizing, or otherwise modifying the weights; parameter count includes any adapter, merger or other modification. [bill text]
- Download includes transfers through a website, command-line tool, or API. [bill text]
- Downloaders: name, country, affiliation, verified email and phone, payment info if applicable. Uploaders: government ID (individuals); formation documents, EIN if applicable, beneficial owners (organizations). [bill text]
- Covered platform: US-based or serves US users, hosts or distributes a covered model. [bill text]
- Data deletion within 2 years of last account access; breach notice within 30 days. [bill text]
- Penalties: platforms up to $50,000 per violation; users who knowingly give false information up to $10,000 per violation. Safe harbor for platforms meeting conditions incl. good-faith reliance. [bill text]
- Commerce (through the Office of ICTS) sets the parameter level within 1 year of enactment and updates at least annually; registration requirement also within 1 year. No open-source or academic carve-out. [bill text]

## Opinions / reactions (not used as facts in the post)
- Coin Center's Peter Van Valkenburgh: "constitutionally suspect". Hugging Face CEO Clem Delangue asked to meet / urged people to speak up. Brad Smith (Microsoft) floated KYC for cloud access a day earlier. [Bankless; Latent Space]
- r/LocalLLaMA called it dystopian; Carmack and Nathan Lambert commented. [Latent Space]

## Contradictions
- Bankless and DigIntoAI describe the size/capability threshold as an independent trigger ("any model above thresholds"); the bill text makes it conditional on a foreign-entity link. Post follows the bill text.
- Section numbering of the definitions differed between reads of the PDF (2(f) vs 8(f)/9); the post cites no section numbers.

## Rejected candidate
- "Claude hid its reasoning in an invented language (Gaberil)": single unverified X thread, no Anthropic confirmation, aggregator-only coverage. Dropped.
