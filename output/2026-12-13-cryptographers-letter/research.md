# Research: Cryptographers' open letter asking Anthropic and OpenAI for model access (2026-12-13)

## Why this topic
Crypto-related posts ran on 2026-12-09 (AI-found crypto weaknesses, P-256) and 2026-12-10 (Claude Usage Policy cryptanalysis ban), within 30 days. This run covers a significant new development: the organized response from the cryptography research community (open letter dated 2026-12-11, 227 signers by 2026-12-13), which neither earlier post covered.

## Facts (with source)
- Dec 5, 2026: Anthropic and OpenAI joint statement. Researchers at each company separately found weaknesses in the mathematics of some cryptography that protects the internet; reported promptly to the US government; access to findings restricted; methods and exact discovery timelines not published; NIST post-quantum standards not affected; not an immediate threat; both moved own PQ migration to first half of 2027 from "several years out"; safeguards added to commercial and internal models against helping develop new attacks on widely used cryptography. [2]
- Dec 8, 2026: Claude changelog. Usage Policy prohibits developing novel or improved methods to break widely used cryptography (including solving the underlying math problems); covers Opus 5.5, Fable 5.2, Mythos 5.2; expected to affect <0.006% of Opus sessions; not meant to restrict non-cryptographic quantum algorithms or finding bugs in cryptography code; adding encryption and fixing outdated cipher suites intended to remain possible; false positives via /feedback in Claude Code. [3]
- Dec 11, 2026: "A Statement from Cryptography Researchers". Signers in personal capacity; by manual count on 2026-12-13: 158 academic faculty/research scientists, 39 industry researchers, 30 students/postdocs = 227. Named signers include Dan Boneh, Cynthia Dwork, Martin Hellman, Bruce Schneier, Matthew Green, Alfred Menezes, Phillip Rogaway, Yael Kalai, Vinod Vaikuntanathan, Philip Zimmermann. Asks for access to state-of-the-art models "under narrow safeguards against misuse"; argues finding vulnerabilities is necessary to design secure cryptography; restrictions on defenders can give attackers an advantage since adversaries can use other models. [1]
- Let's Data Science (Dec 11) reported 80+ names at the time and no response from Anthropic or OpenAI; letter is non-binding and does not specify the access mechanism. [4] Counts in coverage vary (40+, 108, 80+) because the list grew; the post uses the count from the letter page on Dec 13.

## Opinions (labelled as such)
- Paul Grubbs (Dec 8 essay): cryptanalysis and cryptographic design are inseparable, so restrictions will hit ordinary research; Anthropic's wording could cover protocol design; open-weight models are not a full substitute; proposes narrowly tailored safeguards built with cryptographers and access programs not requiring citizenship or clearance. [5]
- Post's own view: the dispute is about sequencing of access, not whether the risk is real; a vetted research track is the middle ground.

## Not used
- Reuters/TNW reports of NSA proposals (clearances, limits on commercial probing): secondary, Reuters said they may not become formal rules; not needed for the post.
- The Terminal article (AI-written, invented byline) used only as a pointer, not as a source.
- Speculation that the weakness concerns P-256 (unconfirmed by the labs).
