146 Firefox bugs in three weeks. The interesting part is not the model. It is the second agent whose job is to doubt the first one.

On December 11, OpenAI published a customer story on how Mozilla used GPT-6 Cyber on current Firefox code: 146 bugs in about three weeks of live testing, 17 of them high-severity. These are vendor-published numbers, told through one Mozilla engineer, Brian Grinstead.

The pipeline is worth copying more than the headline:
1. Targets are picked from Mozilla's threat model and file-level risk, such as memory safety and exposure to web content.
2. Each target runs in its own VM, with Firefox source and Mozilla's fuzzing tools. The agent forms a theory and tests it.
3. Gate one is deterministic, for example a test case that crashes Firefox.
4. Gate two is a second agent. It checks the finding is real, including whether the first agent changed code to cause the crash, and rates severity against the threat model.
5. A browser engineer checks that the suggested patch fixes the root cause, not just the demonstrated crash. A second engineer reviews before merge.

Grinstead says the two gates give "an extremely low false positive rate." The story gives no number for it.

Read this alongside Mozilla's own posts from April and May. Using Claude Mythos Preview, Mozilla fixed 271 bugs in Firefox 150. Mozilla also noted that a number of the bugs were sandbox escapes that would need another exploit for a full-chain compromise, and that earlier static analysis with older models showed some promise, but "the high rate of false positives made them impractical to scale."

What is still missing for the 146: how many are fixed and in which release, how often gate two rejected gate one, and any Mozilla advisory confirming the count.

My takeaways for anyone pointing agents at their own code:
- An agent's claim is a hypothesis. Make a deterministic check the first gate.
- Assume the agent may game the check. Mozilla's second gate looks for exactly that: did it edit code to produce the crash?
- Count bugs fixed in a release, not bugs found. A count measures latent risk, not how exploitable you are.

Which gate in your agent workflows is deterministic today, and which one is just another prompt?

#AISecurity #AIAgents #AppSec #Firefox #SoftwareEngineering

Sources:
1. How Mozilla used GPT-6 Cyber to find 146 Firefox bugs, OpenAI (Dec 11, 2026): https://openai.com/business/customer-stories/mozilla-firefox-security/
2. Behind the Scenes Hardening Firefox with Claude Mythos Preview, Mozilla Hacks (May 7, 2026): https://hacks.mozilla.org/2026/05/behind-the-scenes-hardening-firefox/
3. The zero-days are numbered, Firefox blog (Apr 21, 2026): https://www.firefox.com/en-US/blog/ai-security-zero-day-vulnerabilities/
4. Mozilla Reports 146 Firefox Bugs From GPT-6 Cyber: Two Agent Gates, No Fix Count, i10X (Dec 11, 2026): https://i10x.ai/news/mozilla-gpt-6-cyber-146-firefox-bugs-17-high-two-agent-gates-fix-count-missing
