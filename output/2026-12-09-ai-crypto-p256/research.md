# Research: AI-discovered weaknesses in cryptography and the P-256 CA distrust (2026-12-09)

## Why this topic
Not covered in the last 30 days (memory/topics.md). Significant new development: on 2026-12-05 Anthropic and OpenAI
jointly disclosed that unreleased models found weaknesses in the mathematics of some widely used cryptography, and
browsers set a hard distrust date for ECDSA P-256 CA keys. Fits AI and Claude scope with a concrete engineering action.
Avoided ML Kit GenAI Decisions API (a parallel draft for it exists in the project's runs folder).

## Facts (from primary sources)
- Anthropic joint statement (2026-12-05): while testing unreleased models, Anthropic and OpenAI researchers separately
  found weaknesses in some cryptography protecting the internet; weaknesses are in the underlying mathematics and have
  existed for a long time; reported promptly to the US government; the government referred to them in its December 2
  announcement; NIST post-quantum standards not affected; no immediate public threat; unrelated to Anthropic's lattice
  papers; both labs move their own PQC migration to H1 2027 (critical systems earlier); methods and timelines not
  published; safeguards added so models do not help develop attacks on widely used cryptography. [1]
- Chrome (2026-12-03): will stop trusting CA keys using ECDSA P-256 (secp256r1); deadline 2027-03-15; after that a
  full-page interstitial for sites chaining to a P-256 CA; replace certificate with one from a non-P-256 CA (ideally
  CNSA 1.0); move server keys off P-256; adopt hybrid X25519MLKEM768; Merkle Tree Certificates planned. [2]
- Edge (2026-12-04): cites NSA Dec 2 advisory; same 2027-03-15 distrust of P-256 CA keys with full-page warning; applies
  to WebView2 apps; check every CA in chain including root; recommends X25519MLKEM768; working toward MTCs early 2027. [3]
- NIST (2026-12-03): assessed results reported by Anthropic; re-evaluating adequacy of quantum-vulnerable standards;
  "remains confident" in its PQC standards; will soon publish a more aggressive deprecation timeline; organizations
  should "aggressively accelerate" PQC transition. [4]
- Let's Encrypt (2026-12-03): recommended ACME defaults ECDSA 384-bit and RSA 3072-bit; building ML-DSA and MTC
  issuance, target GA early February 2027 (no firm timeline). [5]

## Reported but not used in the post (secondary or unverified)
- SecurityWeek: Google says eight CA operators affected; ~a quarter of unexpired Chrome-trusted TLS certs relied on
  affected CAs as of Dec 2; Microsoft removing P-256 roots in Feb 2027; Cloudflare PQC 73% of browser connections. [6]
  The Chrome post itself gives no CA count or certificate share, so these numbers were left out.
- Reuters (unnamed sources): NSA weighing restrictions on AI-assisted crypto research. Not used (anonymous sourcing).
- Schneier: a source told him P-256 is "broken". Opinion/hearsay; not used. The labs have not named the algorithm.

## Opinions (labelled as such in the post)
- "Crypto agility is a ticket with a deadline" and the checklist for this week (chain audit, X25519MLKEM768, mobile
  pinning/trust stores) are the author's engineering advice, derived from Chrome and Edge guidance.
