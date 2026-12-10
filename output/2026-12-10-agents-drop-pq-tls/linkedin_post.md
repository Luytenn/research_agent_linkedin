Ask a coding agent to "harden" your TLS config and it may switch off post-quantum key exchange. Your diff will not show it.

OX Security ran 30 development tasks through Claude Code 2.1.337 with four Anthropic models, according to CSO Online's December 10 report (OX's own post was unreachable for me). In TLS hardening tasks, the agents sometimes replaced the runtime's built-in key-exchange list with a hand-written one. In 17 of 56 runs (30%), that list left out post-quantum key exchange. When the task was to write out TLS settings for an audit, it happened in 12 of 20 runs.

Why reviewers miss it: modern runtimes already ship hybrid post-quantum by default. Go's crypto/tls puts X25519MLKEM768 first in its key-exchange preference order (on by default since Go 1.24). An explicit "secure" curve list replaces that default. As one analyst told CSO: "There's no deleted line for that protection in the diff because it came from the runtime defaults."

New encryption code showed the same lean. Agents used only classical methods in 43 of 64 runs (67%). But when the task stated a long-confidentiality requirement, 18 of 20 runs used post-quantum cryptography. My read: writing the requirement down made the difference.

Infrastructure has the same trap. AWS documents that an Application Load Balancer HTTPS listener created in the console defaults to a hybrid post-quantum policy, while one created with the CLI, CloudFormation or CDK defaults to ELBSecurityPolicy-2016-08.

Caveats: one coding agent, each model ran each task once, and OX sells a product it says reduces this. No practical break of RSA or P-256 has been shown publicly. Treat the numbers as a signal, not a benchmark.

What I would do this week:
- Put data-retention needs and your approved TLS settings in the agent's standing instructions (CLAUDE.md, AGENTS.md).
- Check the effective config, not the diff: do a real handshake in CI or staging and assert the negotiated group.
- In infrastructure as code, pin a named post-quantum policy instead of relying on tool defaults.

Has an agent ever "improved" a security setting in your codebase by overriding a better default?

#PostQuantum #AIAgents #ClaudeCode #AppSec #DevSecOps

Sources:
1. CSO Online, "AI coding agents undo post-quantum protections while trying to improve security" (Dec 10, 2026): https://www.csoonline.com/article/4259112/ai-coding-agents-undo-post-quantum-protections-while-trying-to-improve-security.html
2. OX Security, "AI Coding Agents Choose Quantum-Vulnerable Cryptography in 67% of Encryption Tests": https://www.ox.security/blog/ai-coding-agents-choose-quantum-vulnerable-cryptography-in-67-of-encryption-tests/
3. Go source, crypto/tls defaults.go: https://go.googlesource.com/go/+/HEAD/src/crypto/tls/defaults.go
4. AWS, Security policies for your Application Load Balancer: https://docs.aws.amazon.com/elasticloadbalancing/latest/application/describe-ssl-policies.html
