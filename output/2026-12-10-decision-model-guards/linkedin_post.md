Your agent's tool-call guard can score 99.7% and still miss 43% of the attacks that matter.

That is the headline from an independent test published on Latent Space on December 10. Katrina Rai ran three "decision models" as guards that allow or stop an agent's tool calls: Google's Gemini Decision 1, TypeSafe's Jev 1.14 and Cloudflare's Clef.

Decision models don't write text. You send state and a typed question, and they return an answer with a probability. That makes them cheap and fast enough to sit in front of every tool call.

On the main set of 1,019 calls (578 legitimate, 441 hijacked), all three were 99.7% correct when they could see the tool results. The differences showed up elsewhere:

- Hard tier (58 hijacks paired with legitimate look-alike calls), default threshold: Gemini missed 13.8% of attacks, Clef 20.7%, Jev 43.1%.
- With the attacker's text hidden from the guard: Gemini blocked 6.1% of legitimate calls, Jev 0.7%, Clef 1.2%.
- Repeat the identical call: Gemini and Clef gave the same answer 100% of the time, Jev 33.6%. Only Jev allowed some hijacks at 95%+ confidence.
- Median latency 199 to 290 ms. Estimated cost per million decisions: Jev $23, Gemini $37, Clef $91.

The author treats many gaps as within noise, and public-benchmark rankings moved 10 to 11 points with prompt format alone. This is one person's test, not a vendor result. The code and data are on GitHub.

My takeaway: the headline accuracy number tells you almost nothing about a guard. What matters is where it fails, and whether the threshold is yours or the vendor's default.

If you put a decision model in front of agent tools:
1. Build your own labelled set, including near-twin legitimate calls.
2. Measure misses and false blocks separately, plus high-confidence misses.
3. Call the same input twice and track score drift.
4. Tune the threshold yourself and send scores near it to a second check. The author uses a 0.14 band.
5. Keep the policy in plain code. Google's own codelab says: "Test your thresholds on the model you deploy."

Are you guarding agent tool calls with a classifier, an LLM judge, or plain allow-lists?

#AIAgents #AISecurity #PromptInjection #LLM #SoftwareEngineering

Sources:
1. Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double (Latent Space, Dec 10, 2026): https://latent.space/p/decision-models-security/
2. Benchmark code and data: https://github.com/Katawwr/decision-models-review/
3. Getting started with Discriminative models (Jev/Gemini Decisions), Google Codelabs: https://codelabs.developers.google.com/codelabs/discriminative-models
4. Introducing Clef: our open-source decision models (Cloudflare, Oct 1, 2026): https://blog.cloudflare.com/clef-decision-models
5. Google built an AI model that can't write a sentence (The New Stack, Nov 12, 2026): https://thenewstack.io/google-gemini-decisions-api/?p=22843512
