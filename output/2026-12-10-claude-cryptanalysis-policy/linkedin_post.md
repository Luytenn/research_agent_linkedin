Since December 8, asking Claude to find a new way to break widely used cryptography is against Anthropic's Usage Policy. Fixing your weak cipher suites is not.

The policy now prohibits using Claude to develop novel or improved methods to break widely used cryptography, or to solve the math its security relies on. Safeguards are live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2, for every customer, including the Cyber Verification Program for security researchers.

The scope is wider than "don't crack RSA": attacks on current standards, on their post-quantum replacements, and the design of secure protocols. Anthropic expects it to affect fewer than 0.006% of Opus sessions.

Still fine, per the changelog:
- Adding encryption to an app
- Finding bugs in cryptography code
- Fixing outdated cipher suites or weak random seeds, and updating code to current best practices
- Non-cryptographic quantum algorithms

Anthropic admits the safeguards may block some permitted work, like designing new cryptography or overlapping math (number theory, complexity theory). Report false positives with /feedback in Claude Code.

Why now: on December 5, Anthropic and OpenAI said unreleased models had separately found weaknesses in some of the math behind internet cryptography. They say NIST's post-quantum standards are unaffected and there is no immediate public threat, and both moved their own post-quantum migration up to the first half of 2027. NIST asks everyone to "aggressively accelerate".

My read: the model will still help you migrate, but not hunt for the next break. The useful question is whether your crypto inventory is ready for the tighter deprecation timeline NIST says is coming.

This sprint:
1. If you build security tooling on Claude, rerun your crypto test prompts and log false positives.
2. Make "where do we use which algorithm?" answerable in a day, mobile apps, SDKs and pinned certificates included.

Does a policy line like this change how you scope AI-assisted security work?

#Cybersecurity #PostQuantum #Claude #AI #Cryptography #SoftwareEngineering

Sources:
1. Claude changelog, Updates to our Usage Policy and cyber safeguards for cryptanalysis (2026-12-08): https://claude.com/changelog/cyber-safeguards-cryptanalysis
2. Anthropic, Joint statement on recent advances in cryptography (2026-12-05): https://www.anthropic.com/news/joint-statement-cryptography
3. NIST, Statement on recent research and cryptographic security (2026-12-03): https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security
4. The Hacker News, Anthropic bans use of Claude AI to develop new attacks on widely used cryptography (2026-12-09): https://thehackernews.com/2026/12/anthropic-bans-use-of-claude-ai-to.html
