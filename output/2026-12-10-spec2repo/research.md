# Research: Spec2Repo / SpecBench, coding agents building repositories from behavioral specs (2026-12-10)

## Why this topic
New (arXiv v1 2026-12-08, Hugging Face Papers listing ~2026-12-09/10, project page live). Not covered in the last 30 days per memory/topics.md. Related but distinct from the 2026-12-09 patch-quality post (over-engineering, swallowed errors): this one is about agents building whole repositories from a spec and their self-written tests confirming their own reading of it.

## Facts (with sources)
- Name: arXiv title "SpecBench: Evaluating Coding Agents on Specification-Driven Repository Generation"; the project page and Hugging Face listing call it Spec2Repo. [1][2][3]
- arXiv 2612.13254, v1 submitted 2026-12-08 14:17 UTC, cs.SE, 47 authors. [1]
- 150 tasks, five languages (Python, TypeScript, Rust, Java, Go); natural-language behavioral spec + empty workspace; design decisions left to the agent. [1][2]
- 16,597 hidden tests against the declared public interface only, grouped into 1,962 capabilities; metric FCR = share of capabilities whose tests all pass. [1][2]
- Every test passes on the reference implementation and fails on an interface-only stub; specs deliberately depart from upstream behavior; median spec 3,796 words, median 8 cross-view invariants; Harbor format. [2]
- Six frontier models x two scaffolds (bash-only mini-swe-agent, production CLI agent) = 12 configurations. [2]
- Best FCR 73.2% (Claude Opus 5, mini-swe-agent); GPT 5.6 Sol mini-swe-agent 66.6% ($1.08 median/run); Qwen 3.8 Max 59.7% ($13.02); Opus 5 mini-swe-agent $11.20 median/run. [2]
- Best resolved 8.7% (13 of 150); 118 tasks resolved by no configuration. [1][2]
- FCR trails test pass rate by 19 to 32 points in every configuration. [2]
- About half of lost capabilities miss exactly one behavior (arXiv: one or two). [1][2]
- Integration failures concentrate at component hand-offs: in 71.5% of sampled failures, the chained atomic tests all passed. [2]
- Most failures: code exists but is wrong; 22.7% no code handles the condition; 5.8% interface absent. [2]
- Self-tests: in 79.2% of 1,800 runs the last self-test before submission passed; those runs delivered about the same as the average run (mean FCR 60% vs 59%). Self-tests rarely combine interfaces of two or more capabilities; assertions follow the implementation; tests are written "from the same reading of the specification as the code". More steps helped in 2 of 12 configs, more test commands in 3 of 12. [2]
- Anthropic Engineering (2026-03-24, Prithvi Rajasekaran): agents "reliably skew positive when grading their own work"; separating the doer from the judge "proves to be a strong lever"; tuning a standalone evaluator to be skeptical is more tractable. [4]

## Opinions / interpretation (author's)
- Takeaways in the post (independent acceptance tests, cross-component tests first, review against the spec) are the post author's views, consistent with [2] and [4].

## Not used / caveats
- The other three of the six models and the CLI agent are not named on the project page fetch; not used.
- arXiv HTML full text was rate-limited by the fetch service (two tries); several numbers rest on the project page only (Opus 5 + mini-swe-agent pairing, 13/150, 118, "exactly one behavior", 71.5%, 79.2%, 60 vs 59).
- Cost figures not used in the post.
- HF listing shows "Dec 9" without a year and "submitted Dec 10".

## Sources
1. https://arxiv.org/abs/2612.13254
2. https://openenvision.org/Spec2Repo/
3. https://huggingface.co/papers/2612.13254
4. https://www.anthropic.com/engineering/harness-design-long-running-apps
