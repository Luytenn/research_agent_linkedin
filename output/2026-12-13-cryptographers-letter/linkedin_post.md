227 cryptographers, including Martin Hellman, Dan Boneh and Bruce Schneier, just asked Anthropic and OpenAI for one thing: let them keep attacking cryptography with frontier models.

What happened. On December 5, Anthropic and OpenAI said their researchers had separately found weaknesses in the mathematics behind some widely used internet cryptography. They reported them to the US government, kept the methods private, and said NIST's post-quantum standards are not affected. Both also said they were adding safeguards so their models won't help develop new attacks on widely used cryptography.

On December 8, Claude's Usage Policy made that concrete: no developing novel or improved methods to break widely used cryptography, live on Opus 5.5, Fable 5.2 and Mythos 5.2. Anthropic expects it to touch fewer than 0.006% of Opus sessions.

On December 11, an open letter answered. Its signers (158 academics, 39 industry researchers, 30 students and postdocs, signing personally) argue that finding vulnerabilities is how secure cryptography gets designed, and that restricting defenders can hand attackers an advantage, since adversaries can use other models. They ask for access to state-of-the-art models "under narrow safeguards against misuse." Let's Data Science reported no response from either company.

My read: both sides agree the risk is real. The disagreement is who gets the strongest tools first. A narrow, vetted research-access track looks like the obvious middle ground. Cryptographer Paul Grubbs makes the sharper case: designing a scheme and attacking it are the same work, so a broad rule will also catch design research.

What it means for engineering teams today:
- Ordinary crypto engineering is still in scope. Anthropic's notice keeps adding encryption, fixing bugs in crypto code and replacing outdated cipher suites allowed.
- Expect false positives near the line. If a legitimate session gets blocked in Claude Code, report it with /feedback instead of rewording around it.
- The urgent work is not attacks, it is migration. Both labs moved their own post-quantum migration to the first half of 2027. If you have not inventoried where you use classical key exchange and signatures, start there.

Where should the line sit: vetted access for named researchers, or the same rules for everyone?

#Cryptography #AI #Cybersecurity #PostQuantum #Anthropic #OpenAI

Sources:
1. A Statement from Cryptography Researchers (Dec 11, 2026): https://cryptography-letter.ai/
2. Anthropic and OpenAI joint statement (Dec 5, 2026): https://www.anthropic.com/news/joint-statement-cryptography
3. Claude changelog (Dec 8, 2026): https://claude.com/changelog/cyber-safeguards-cryptanalysis
4. Let's Data Science (Dec 11, 2026): https://letsdatascience.com/news/cryptographers-urge-anthropic-and-openai-to-grant-researcher-b2380fca
5. Paul Grubbs essay (Dec 8, 2026): https://web.eecs.umich.edu/~paulgrub/essay.html
