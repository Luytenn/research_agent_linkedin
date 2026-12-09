Two AI labs found weaknesses in the math behind internet cryptography. Browsers have already set a date: March 15, 2027.

On December 5, Anthropic and OpenAI published a joint statement. While testing unreleased models, their researchers separately found weaknesses in some of the cryptography that protects the internet. The statement says the problems are in the underlying mathematics, not in a bug, and have existed for a long time. Both reported to the US government first, are not publishing methods, and say NIST's post-quantum standards are unaffected and there is no immediate public threat.

Neither lab has named the algorithms. But the response is concrete. Citing the NSA's December 2 advisory, Chrome (December 3) and Microsoft Edge (December 4) announced that from March 15, 2027 they will stop trusting CA certificates with ECDSA P-256 keys. Sites that chain to such a CA will get a full-page warning. Edge says this also applies to apps using WebView2.

NIST says it remains confident in its post-quantum standards, is re-evaluating how long quantum-vulnerable algorithms stay adequate, and asks organizations to "aggressively accelerate" their transition. Let's Encrypt now recommends 384-bit ECDSA and 3072-bit RSA as client defaults, and is working toward ML-DSA and Merkle Tree Certificates, targeting early February 2027.

Why it matters: the US government's December 2 announcement referenced the labs' findings, and two days later two browsers had a distrust date. Crypto agility is no longer a slide. It is a ticket with a deadline.

What I would check this week:
- Every certificate chain you serve, root included: any P-256 CA key?
- Servers and clients: is hybrid X25519MLKEM768 key agreement on?
- Mobile apps: certificate pinning, custom trust stores and backend calls that will break when a CA is replaced.

Is your team's crypto inventory good enough to answer "where do we use P-256?" in a day?

#Cybersecurity #PostQuantum #AI #Cryptography #SoftwareEngineering

Sources:
1. Anthropic, Joint statement on recent advances in cryptography (2026-12-05): https://www.anthropic.com/news/joint-statement-cryptography
2. Google, Keeping HTTPS connections safe in Chrome (2026-12-03): https://blog.google/security/keeping-https-connections-safe-in-chrome/
3. Microsoft Edge Blog, Post-quantum certificate changes coming to Microsoft Edge (2026-12-04): https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/
4. NIST, Statement on recent research and cryptographic security (2026-12-03): https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security
5. Let's Encrypt, Crypto algorithms update (2026-12-03): https://letsencrypt.org/2026/12/03/crypto-algorithms.html
6. SecurityWeek coverage (2026-12-07): https://www.securityweek.com/openai-anthropic-confirm-cryptographic-flaws-as-browsers-move-away-from-p-256
