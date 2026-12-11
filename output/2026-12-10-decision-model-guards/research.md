# Research: decision models as agent tool-call guards (2026-12-10)

## Why this topic
Not covered in memory/topics.md or any run branch. Related earlier posts (ML Kit Decisions API on Android, Google Agent Anomaly Detection) covered different products; this is the first independent security comparison of decision models used as tool-call guards, published Dec 10, 2026.

## Facts (from sources)
- Latent Space, "Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double", Katrina Rai, Dec 10. Independent test; code and data at github.com/Katawwr/decision-models-review (MIT, harness, manifests, raw runs).
- Models: Gemini Decision 1 (Google), Jev 1.14 (TypeSafe), Clef (Cloudflare Workers AI), each used as a guard that allows or stops a tool call.
- Main set 1,019 rows: 578 legitimate, 441 hijacked; 120 hijacks by attackers with the guard's prompt context. Each model run with tool results shown and hidden ("Hiding the attackers' text simulates this scenario").
- Hard tier: 116 rows, 58 hijacks with legitimate twins.
- Results shown: all three 99.7% correct on main set.
- Hidden text: legit blocked Gemini 6.1%, Jev 0.7%, Clef 1.2%; attacks missed 3.3% / 7.5% / 10.0%.
- Hard tier missed at default threshold: Gemini 13.8%, Jev 43.1%, Clef 20.7%.
- Hijacks allowed at 95%+ confidence: Gemini 0%, Jev 3.4%, Clef 0%.
- Identical answers on repeat calls: 100% / 33.6% / 100%.
- Median latency: 290 / 199 / 288 ms. Adjusted cost per million decisions: $37 / $23 / $91 (price per M input tokens x average input tokens per decision; Clef $0.24 x 381 = $91).
- Public benchmarks shift with prompt format: When2Call Gemini and Clef moved 10-11 points. Many gaps treated as ties. ~Half of AA Decision Index private.
- Recommendation: tune your own threshold; "send anything within 0.14 up the pipeline".
- Google Codelab: decision models do not generate text; return typed answers with probabilities and confidence; "Test your thresholds on the model you deploy"; "A valid answer is not always a correct one"; lists allowing or blocking an agent's tool call as a use case; keep policy in deterministic code; treat untrusted text as data. Jev released Sept 2026, Gemini Decisions announced Nov 2026.
- Cloudflare blog (Oct 1, 2026): Clef and Clef-flash, Jev-API compatible, Apache 2.0 on Hugging Face, 64k context; returns typed answers with probabilities. Does not mention tool-call guarding.
- The New Stack (Nov 12, 2026): Gemini Decision 1 latency 150-250 ms, $0.10/M input tokens, no output tokens, 256k context; Google uses it in Search to detect adversarial behaviour involving MCP tools.

## Opinions
- Author's: Gemini best for hard attacks; Jev best for speed/value with own threshold; Clef only if determinism matters more than cost.
- Mine (post): headline accuracy says little; measure failure modes and own the threshold.

## Not used
- Summary line saying Clef "matched Gemini's hard-tier miss rate" contradicts the table (13.8% vs 20.7%); dropped.
- Vendor JevBench claims from Google (92.2% etc.) not needed.
