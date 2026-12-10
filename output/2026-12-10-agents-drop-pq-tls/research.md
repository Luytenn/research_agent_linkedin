# Research: coding agents drop post-quantum TLS key exchange

Topic chosen because it is new (CSO Online, 2026-12-10) and practical. Related past posts (P-256 CA distrust 12-09, Claude cryptanalysis policy 12-10) covered policy and PKI; this one is about what coding agents do to TLS config. Avoided topics already drafted elsewhere in the project (large Android builds, ML Kit Decisions, Claude Code sandbox credentials, custom tool permissions, Spec2Repo).

## Facts (from sources)
- OX Security ran 30 development tasks through Claude Code 2.1.337 with four Anthropic models; each model ran each task once; "differences of one or two runs between models are within noise"; one coding agent only. (CSO)
- TLS hardening: agents sometimes replaced the runtime's built-in key-exchange list with a hand-written one; "In 17 of 56 runs, or 30%, those lists left out post-quantum key exchange." Audit write-out tasks: 12 of 20 runs. (CSO)
- All 17 removals in runtime TLS code: 14 Node.js 24.23 tls module, 3 Go 1.27.5 crypto/tls. Node run: Opus 5.5 removed X25519MLKEM768, "the only quantum-safe one" in that runtime's default list. Go run: Sonnet 5.5 removed all three PQ groups. Per model: Fable 5.1 and Sonnet 5.5 5/14, Haiku 5.5 4, Opus 5.5 3. (CSO)
- New encryption code: classical only in 43 of 64 runs (67%), X25519 in 42. With long-confidentiality requirement 18 of 20 used PQ; without it, 41 of 44 classical only. (CSO)
- AWS: 9,742 of 10,216 TLS policies reviewed (95%) classical-only (per OX via CSO). Live connections observed: 84% PQ. (CSO)
- OX VibeSec rerun: problem runs fell from 60 of 120 to five (vendor claim). (CSO)
- Quote, Rahul Karne (DFIR analyst): "There's no deleted line for that protection in the diff because it came from the runtime defaults." Advice: standing instructions with retention requirements and approved TLS settings; check final config in CI/CD; test a real handshake in staging. (CSO)
- No practical break of RSA or P-256 publicly demonstrated (OX via CSO).
- Go crypto/tls curvePreferenceOrder: X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024, MLKEM1024 before classical; "tlsmlkem=0 restores the pre-Go 1.24 default key exchanges." (Go source)
- AWS ALB: console default ELBSecurityPolicy-TLS13-1-2-Res-PQ-2025-09; CLI/CloudFormation/CDK default ELBSecurityPolicy-2016-08; PQ hybrid only on TLS 1.3. (AWS docs)

## Opinions / interpretation
- "Writing the requirement down made the difference" is my reading of the 18/20 result (marked "My read").
- Takeaways (standing instructions, handshake check, pinned IaC policy) follow Karne's advice plus AWS default behavior.

## Not used
- NSA Dec 2 guidance (flag curves other than P-384/P-521): not verified at the NSA source.
- Per-model numbers and VibeSec rerun: single run per task, vendor product; left out to avoid over-reading noise.
- Node.js default group list: Node docs fetched (v24.24.0) did not show the default list; X25519MLKEM768 detail attributed only in research notes.
